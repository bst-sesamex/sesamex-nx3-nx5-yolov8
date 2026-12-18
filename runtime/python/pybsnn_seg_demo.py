import argparse
import math
import os
import sys
import time

import cv2
import numpy as np
from pybsnn import BSNNLite


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))


def softmax(x, axis=-1):
    e_x = np.exp(x - np.max(x, axis=axis, keepdims=True))
    return e_x / (e_x.sum(axis=axis, keepdims=True) + 1e-6)


class YOLOv8OfficialSegDemo:
    def __init__(self, model_path, conf_threshold=0.25, iou_threshold=0.45):
        self.model = BSNNLite(model_path)
        self.out_info = self.model.get_output_info() if hasattr(self.model, "get_output_info") else None
        self.conf_threshold = conf_threshold
        self.iou_threshold = iou_threshold
        self.input_size = (640, 640)
        self.strides = [8, 16, 32]
        self.dfl_conv = np.arange(16, dtype=np.float32)
        p = min(max(float(conf_threshold), 1e-6), 1.0 - 1e-6)
        self.logit_thr = math.log(p / (1.0 - p))

    def preprocess(self, img):
        h, w = img.shape[:2]
        r = min(self.input_size[0] / h, self.input_size[1] / w)
        sw, sh = int(round(w * r)), int(round(h * r))
        dw, dh = (self.input_size[1] - sw) / 2, (self.input_size[0] - sh) / 2
        inter = cv2.resize(img, (sw, sh), interpolation=cv2.INTER_LINEAR)
        padded = cv2.copyMakeBorder(
            inter,
            int(round(dh - 0.1)), int(round(dh + 0.1)),
            int(round(dw - 0.1)), int(round(dw + 0.1)),
            cv2.BORDER_CONSTANT, value=(114, 114, 114),
        )
        return np.ascontiguousarray(cv2.cvtColor(padded, cv2.COLOR_BGR2RGB).transpose(2, 0, 1), dtype=np.uint8)

    def _decode_and_nms(self, all_boxes, all_scores, all_cids, all_coeffs, proto_hwc, proto_scale):
        if not all_boxes:
            return []
        indices = cv2.dnn.NMSBoxes(all_boxes, all_scores, self.conf_threshold, self.iou_threshold)
        results = []
        if len(indices) == 0:
            return results
        ph, pw = proto_hwc.shape[:2]
        scale_p = float(pw) / float(self.input_size[0])
        proto_f = proto_hwc.astype(np.float32) if proto_hwc.dtype == np.float32 else None
        for idx in indices.flatten():
            box = all_boxes[idx]
            x1, y1, x2, y2 = box
            px1 = max(0, min(pw, int(math.floor(x1 * scale_p))))
            py1 = max(0, min(ph, int(math.floor(y1 * scale_p))))
            px2 = max(0, min(pw, int(math.ceil(x2 * scale_p))))
            py2 = max(0, min(ph, int(math.ceil(y2 * scale_p))))
            coeff = all_coeffs[idx]
            if px2 > px1 and py2 > py1:
                crop = proto_hwc[py1:py2, px1:px2] if proto_f is None else proto_f[py1:py2, px1:px2]
                mask_crop = (crop.astype(np.float32) * np.float32(proto_scale)) @ coeff
            else:
                mask_crop = np.empty((0, 0), dtype=np.float32)
            results.append({
                "box": box,
                "score": all_scores[idx],
                "class_id": all_cids[idx],
                "mask_crop": mask_crop,
                "proto_rect": (px1, py1, px2, py2),
            })
        return results

    def postprocess(self, raw_outputs):
        det_heads, coeff_heads = raw_outputs[0:3], raw_outputs[3:6]
        proto = raw_outputs[6].astype(np.float32)
        all_boxes, all_scores, all_cids, all_coeffs = [], [], [], []
        for i, stride in enumerate(self.strides):
            det_out, coeff_out = det_heads[i], coeff_heads[i]
            reg, cls = det_out[:, :, :64], det_out[:, :, 64:]
            ys, xs = np.nonzero(cls.max(axis=-1) > self.logit_thr)
            if ys.size == 0:
                continue
            cls_sel = sigmoid(cls[ys, xs])
            cids = np.argmax(cls_sel, axis=1)
            scores = cls_sel[np.arange(len(cids)), cids]
            reg_sel = softmax(reg[ys, xs].reshape(-1, 4, 16), axis=2) @ self.dfl_conv
            coeff_sel = coeff_out[ys, xs].astype(np.float32)
            for j in range(len(ys)):
                gx, gy = float(xs[j]) + 0.5, float(ys[j]) + 0.5
                ltrb = reg_sel[j]
                all_boxes.append([
                    (gx - float(ltrb[0])) * stride, (gy - float(ltrb[1])) * stride,
                    (gx + float(ltrb[2])) * stride, (gy + float(ltrb[3])) * stride,
                ])
                all_scores.append(float(scores[j]))
                all_cids.append(int(cids[j]))
                all_coeffs.append(coeff_sel[j])
        return self._decode_and_nms(all_boxes, all_scores, all_cids, all_coeffs, proto, 1.0)

    def postprocess_raw(self, raw_outputs):
        det_heads, coeff_heads = raw_outputs[0:3], raw_outputs[3:6]
        proto = raw_outputs[6]
        proto_scale = float(self.out_info[6].get("scale", 1.0))
        all_boxes, all_scores, all_cids, all_coeffs = [], [], [], []
        for i, stride in enumerate(self.strides):
            det_out, coeff_out = det_heads[i], coeff_heads[i]
            det_info, coeff_info = self.out_info[i], self.out_info[3 + i]
            det_sc = float(det_info.get("scale", 1.0))
            coeff_sc = float(coeff_info.get("scale", 1.0))
            reg, cls = det_out[:, :, :64], det_out[:, :, 64:]

            if not det_info.get("per_channel", False) and det_sc > 0.0 and cls.dtype in (np.int8, np.int16):
                raw_thr = math.floor(self.logit_thr / det_sc)
                ys, xs = np.nonzero(cls.max(axis=-1) > raw_thr)
                if ys.size == 0:
                    continue
                cls_f = cls[ys, xs].astype(np.float32) * np.float32(det_sc)
                reg_f = reg[ys, xs].astype(np.float32) * np.float32(det_sc)
            else:
                cls_f_all = cls.astype(np.float32) * np.asarray(det_info.get("scales", [det_sc]), dtype=np.float32)[64:]
                ys, xs = np.nonzero(cls_f_all.max(axis=-1) > self.logit_thr)
                if ys.size == 0:
                    continue
                cls_f = cls_f_all[ys, xs]
                reg_f = reg[ys, xs].astype(np.float32) * np.asarray(det_info.get("scales", [det_sc]), dtype=np.float32)[:64]

            cls_sel = sigmoid(cls_f)
            cids = np.argmax(cls_sel, axis=1)
            scores = cls_sel[np.arange(len(cids)), cids]
            keep_m = scores > self.conf_threshold
            if not keep_m.any():
                continue
            ys, xs, scores, cids, reg_f = ys[keep_m], xs[keep_m], scores[keep_m], cids[keep_m], reg_f[keep_m]
            reg_sel = softmax(reg_f.reshape(-1, 4, 16), axis=2) @ self.dfl_conv
            coeff_sel = coeff_out[ys, xs].astype(np.float32) * np.float32(coeff_sc)
            for j in range(len(ys)):
                gx, gy = float(xs[j]) + 0.5, float(ys[j]) + 0.5
                ltrb = reg_sel[j]
                all_boxes.append([
                    (gx - float(ltrb[0])) * stride, (gy - float(ltrb[1])) * stride,
                    (gx + float(ltrb[2])) * stride, (gy + float(ltrb[3])) * stride,
                ])
                all_scores.append(float(scores[j]))
                all_cids.append(int(cids[j]))
                all_coeffs.append(coeff_sel[j])
        return self._decode_and_nms(all_boxes, all_scores, all_cids, all_coeffs, proto, proto_scale)

    @staticmethod
    def draw_seg(img, results):
        h, w = img.shape[:2]
        gain = min(640 / h, 640 / w)
        pad_w, pad_h = (640 - w * gain) / 2, (640 - h * gain) / 2
        rng = np.random.default_rng(42)
        palette = rng.integers(40, 255, size=(81, 3), dtype=np.uint8)
        for res in results:
            x1, y1, x2, y2 = res["box"]
            color = palette[res["class_id"] % 81]
            ox1 = max(0, min(w, int(round((x1 - pad_w) / gain))))
            oy1 = max(0, min(h, int(round((y1 - pad_h) / gain))))
            ox2 = max(0, min(w, int(round((x2 - pad_w) / gain))))
            oy2 = max(0, min(h, int(round((y2 - pad_h) / gain))))
            bw, bh = ox2 - ox1, oy2 - oy1
            mc = res.get("mask_crop")
            if bw > 0 and bh > 0 and mc is not None and mc.size > 0:
                m_box = cv2.resize(mc, (bw, bh), interpolation=cv2.INTER_LINEAR) > 0.0
                roi = img[oy1:oy2, ox1:ox2]
                roi[m_box] = (roi[m_box].astype(np.float32) * 0.6 + color.astype(np.float32) * 0.4).astype(np.uint8)
            cv2.rectangle(img, (ox1, oy1), (ox2, oy2), color.tolist(), 2)
        return img

    def run(self, image_path):
        img = cv2.imread(image_path)
        if img is None:
            return None, None
        inp = self.preprocess(img)
        if self.out_info is not None:
            _ = self.model.inference([inp], dequant=False)
            t0 = time.perf_counter()
            raw_outputs = self.model.inference([inp], dequant=False)
            print(f"-> bsnn model inference time : {(time.perf_counter() - t0) * 1000.0:.3f} ms")
            results = self.postprocess_raw(raw_outputs)
        else:
            _ = self.model.inference([inp])
            t0 = time.perf_counter()
            raw_outputs = self.model.inference([inp])
            print(f"-> bsnn model inference time : {(time.perf_counter() - t0) * 1000.0:.3f} ms")
            results = self.postprocess(raw_outputs)
        return results, self.draw_seg(img.copy(), results)


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.normpath(os.path.join(base_dir, "../../../../../utils/py_utils/deploy")))
    from pybsnn_paths import resolve_model_dir, resolve_prebuild_asset

    parser = argparse.ArgumentParser(description="YOLOv8 Official PyBSNN Seg Demo")
    parser.add_argument("--model", default=resolve_model_dir(base_dir, "yolov8n-seg"))
    parser.add_argument("--image", default=resolve_prebuild_asset(base_dir, "bus.jpg"))
    parser.add_argument("--output", default="pybsnn_seg_result.jpg")
    args = parser.parse_args()

    print(f"Running YOLOv8 Official Seg Demo...\nModel: {args.model}\nImage: {args.image}")
    demo = YOLOv8OfficialSegDemo(args.model)
    results, vis = demo.run(args.image)
    if results is None:
        sys.exit(1)
    cv2.imwrite(args.output, vis)
    print(f"Detected {len(results)} objects with masks. Saved to {args.output}")


if __name__ == "__main__":
    main()
