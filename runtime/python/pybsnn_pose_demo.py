import argparse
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


class YOLOv8OfficialPoseDemo:
    SKELETON = [
        [16, 14], [14, 12], [17, 15], [15, 13], [12, 13], [6, 12],
        [7, 13], [6, 7], [6, 8], [7, 9], [8, 10], [9, 11], [2, 3],
        [1, 2], [1, 3], [2, 4], [3, 5], [4, 6], [5, 7],
    ]
    PALETTE = np.array([
        [255, 128, 0], [255, 153, 51], [255, 178, 102], [230, 230, 0], [255, 153, 255],
        [153, 204, 255], [255, 102, 255], [255, 51, 255], [102, 178, 255], [51, 153, 255],
        [255, 153, 153], [255, 102, 102], [255, 51, 51], [153, 255, 153], [102, 255, 102],
        [51, 255, 51], [0, 255, 0], [0, 0, 255], [255, 0, 0], [255, 255, 255],
    ], dtype=np.uint8)

    def __init__(self, model_path, conf_threshold=0.25, iou_threshold=0.45):
        self.model = BSNNLite(model_path)
        self.conf_threshold = conf_threshold
        self.iou_threshold = iou_threshold
        self.input_size = (640, 640)
        self.strides = [8, 16, 32]
        self.dfl_conv = np.arange(16, dtype=np.float32)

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

    def postprocess(self, raw_outputs):
        all_boxes, all_scores, all_kpts = [], [], []
        for i, stride in enumerate(self.strides):
            det_out, kpt_out = raw_outputs[i], raw_outputs[i + 3]
            reg, cls = det_out[:, :, :64], det_out[:, :, 64:]
            probs = sigmoid(cls[..., 0])
            ys, xs = np.where(probs > self.conf_threshold)
            for y, x in zip(ys, xs):
                ltrb = np.dot(softmax(reg[y, x].reshape(4, 16), axis=1), self.dfl_conv)
                gx, gy = x + 0.5, y + 0.5
                all_boxes.append([(gx - ltrb[0]) * stride, (gy - ltrb[1]) * stride,
                                  (gx + ltrb[2]) * stride, (gy + ltrb[3]) * stride])
                all_scores.append(float(probs[y, x]))
                raw_kp = kpt_out[y, x].reshape(17, 3)
                kpts = np.zeros((17, 3), dtype=np.float32)
                kpts[:, 0] = (raw_kp[:, 0] * 2.0 + x) * stride
                kpts[:, 1] = (raw_kp[:, 1] * 2.0 + y) * stride
                kpts[:, 2] = sigmoid(raw_kp[:, 2])
                all_kpts.append(kpts)
        if not all_boxes:
            return []
        indices = cv2.dnn.NMSBoxes(all_boxes, all_scores, self.conf_threshold, self.iou_threshold)
        results = []
        if len(indices) > 0:
            for idx in indices.flatten():
                results.append({"box": all_boxes[idx], "score": all_scores[idx], "keypoints": all_kpts[idx]})
        return results

    def draw_pose(self, img, results):
        h, w = img.shape[:2]
        gain = min(640 / h, 640 / w)
        pad_w, pad_h = (640 - w * gain) / 2, (640 - h * gain) / 2
        for res in results:
            x1, y1, x2, y2 = res["box"]
            cv2.rectangle(
                img,
                (int((x1 - pad_w) / gain), int((y1 - pad_h) / gain)),
                (int((x2 - pad_w) / gain), int((y2 - pad_h) / gain)),
                (0, 255, 0), 2,
            )
            pts = []
            for kp in res["keypoints"]:
                kx, ky, conf = int((kp[0] - pad_w) / gain), int((kp[1] - pad_h) / gain), kp[2]
                pts.append((kx, ky, conf))
                if conf > 0.5:
                    cv2.circle(img, (kx, ky), 5, (0, 255, 255), -1)
            for idx, (s0, s1) in enumerate(self.SKELETON):
                p1, p2 = pts[s0 - 1], pts[s1 - 1]
                if p1[2] > 0.5 and p2[2] > 0.5:
                    color = tuple(int(c) for c in self.PALETTE[idx % len(self.PALETTE)])
                    cv2.line(img, (p1[0], p1[1]), (p2[0], p2[1]), color, 2)
        return img

    def run(self, image_path):
        img = cv2.imread(image_path)
        if img is None:
            return None, None
        inp = self.preprocess(img)
        _ = self.model.inference([inp])
        t0 = time.perf_counter()
        raw_outputs = self.model.inference([inp])
        print(f"-> bsnn model inference time : {(time.perf_counter() - t0) * 1000.0:.3f} ms")
        results = self.postprocess(raw_outputs)
        return results, self.draw_pose(img.copy(), results)


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.normpath(os.path.join(base_dir, "../../../../../utils/py_utils/deploy")))
    from pybsnn_paths import resolve_model_dir, resolve_prebuild_asset

    parser = argparse.ArgumentParser(description="YOLOv8 Official PyBSNN Pose Demo")
    parser.add_argument("--model", default=resolve_model_dir(base_dir, "yolov8n-pose"))
    parser.add_argument("--image", default=resolve_prebuild_asset(base_dir, "bus.jpg"))
    parser.add_argument("--output", default="pybsnn_pose_result.jpg")
    args = parser.parse_args()

    print(f"Running YOLOv8 Official Pose Demo...\nModel: {args.model}\nImage: {args.image}")
    demo = YOLOv8OfficialPoseDemo(args.model)
    results, vis = demo.run(args.image)
    if results is None:
        sys.exit(1)
    cv2.imwrite(args.output, vis)
    print(f"Detected {len(results)} persons. Saved to {args.output}")


if __name__ == "__main__":
    main()
