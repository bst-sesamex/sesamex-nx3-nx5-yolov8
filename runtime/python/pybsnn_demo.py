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
    return e_x / e_x.sum(axis=axis, keepdims=True)


class YOLOv8OfficialDemo:
    def __init__(self, model_path, conf_threshold=0.25, iou_threshold=0.45):
        self.model = BSNNLite(model_path)
        self.conf_threshold = conf_threshold
        self.iou_threshold = iou_threshold
        self.input_size = (640, 640)
        self.strides = [8, 16, 32]
        self.dfl_conv = np.arange(16, dtype=np.float32)

    def preprocess(self, img):
        height, width = img.shape[:2]
        r = min(self.input_size[0] / height, self.input_size[1] / width)
        scale_w, scale_h = int(round(width * r)), int(round(height * r))
        dw, dh = (self.input_size[1] - scale_w) / 2, (self.input_size[0] - scale_h) / 2

        inter_img = cv2.resize(img, (scale_w, scale_h), interpolation=cv2.INTER_LINEAR)
        top, bottom = int(round(dh - 0.1)), int(round(dh + 0.1))
        left, right = int(round(dw - 0.1)), int(round(dw + 0.1))

        padded = cv2.copyMakeBorder(
            inter_img, top, bottom, left, right, cv2.BORDER_CONSTANT, value=(114, 114, 114)
        )
        img_rgb = cv2.cvtColor(padded, cv2.COLOR_BGR2RGB)
        return np.ascontiguousarray(img_rgb.transpose(2, 0, 1), dtype=np.uint8)

    def postprocess(self, raw_outputs):
        all_boxes, all_scores, all_class_ids = [], [], []
        is_paired = len(raw_outputs) == 6
        for i, stride in enumerate(self.strides):
            if is_paired:
                reg, cls = raw_outputs[i * 2], raw_outputs[i * 2 + 1]
            else:
                out = raw_outputs[i]
                reg, cls = out[:, :, :64], out[:, :, 64:]

            probs = sigmoid(cls)
            y_idxs, x_idxs = np.where(np.max(probs, axis=-1) > self.conf_threshold)
            for y, x in zip(y_idxs, x_idxs):
                score = float(np.max(probs[y, x]))
                class_id = int(np.argmax(probs[y, x]))
                ltrb = np.dot(softmax(reg[y, x].reshape(4, 16), axis=1), self.dfl_conv)
                gx, gy = x + 0.5, y + 0.5
                all_boxes.append([(gx - ltrb[0]) * stride, (gy - ltrb[1]) * stride,
                                  (gx + ltrb[2]) * stride, (gy + ltrb[3]) * stride])
                all_scores.append(score)
                all_class_ids.append(class_id)

        if not all_boxes:
            return []
        indices = cv2.dnn.NMSBoxes(all_boxes, all_scores, self.conf_threshold, self.iou_threshold)
        results = []
        if len(indices) > 0:
            for idx in indices.flatten():
                results.append({"box": all_boxes[idx], "score": all_scores[idx], "class_id": all_class_ids[idx]})
        return results

    def run(self, image_path):
        img_orig = cv2.imread(image_path)
        if img_orig is None:
            print(f"Error: Could not read image {image_path}")
            return None, None
        img_input = self.preprocess(img_orig)
        _ = self.model.inference([img_input])
        t0 = time.perf_counter()
        raw_outputs = self.model.inference([img_input])
        infer_ms = (time.perf_counter() - t0) * 1000.0
        print(f"-> bsnn model inference time : {infer_ms:.3f} ms")
        return self.postprocess(raw_outputs), img_orig


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.normpath(os.path.join(base_dir, "../../../../../utils/py_utils/deploy")))
    from pybsnn_paths import resolve_model_dir, resolve_prebuild_asset

    parser = argparse.ArgumentParser(description="YOLOv8 Official PyBSNN Det Demo")
    parser.add_argument("--model", default=resolve_model_dir(base_dir, "yolov8n"))
    parser.add_argument("--image", default=resolve_prebuild_asset(base_dir, "bus.jpg"))
    parser.add_argument("--output", default="pybsnn_result.jpg")
    parser.add_argument("--conf", type=float, default=0.25)
    parser.add_argument("--iou", type=float, default=0.45)
    args = parser.parse_args()

    print(f"Running YOLOv8 Official Det Demo...\nModel: {args.model}\nImage: {args.image}")
    demo = YOLOv8OfficialDemo(args.model, conf_threshold=args.conf, iou_threshold=args.iou)
    results, img = demo.run(args.image)
    if results is None:
        sys.exit(1)

    h, w = img.shape[:2]
    gain = min(640 / h, 640 / w)
    pad_w, pad_h = (640 - w * gain) / 2, (640 - h * gain) / 2
    for res in results:
        x1, y1, x2, y2 = res["box"]
        x1, y1 = int((x1 - pad_w) / gain), int((y1 - pad_h) / gain)
        x2, y2 = int((x2 - pad_w) / gain), int((y2 - pad_h) / gain)
        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
        label = f"class {res['class_id']} {res['score']:.2f}"
        cv2.putText(img, label, (x1, max(15, y1 - 8)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        print(f" - {label} at [{x1}, {y1}, {x2}, {y2}]")

    cv2.imwrite(args.output, img)
    print(f"Detected {len(results)} objects. Saved result to {args.output}")


if __name__ == "__main__":
    main()
