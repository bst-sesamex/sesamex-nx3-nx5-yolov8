import argparse
import glob
import json
import os
import sys
import time

import cv2
import numpy as np
from pybsnn import BSNNLite


def softmax(x):
    e = np.exp(x - np.max(x))
    return e / np.sum(e)


def _read_input_pitch(model_dir):
    metas = sorted(glob.glob(os.path.join(model_dir, "*.meta")))
    if not metas:
        return (224, 224), (256, 224)
    with open(metas[0], "r", encoding="utf-8") as f:
        meta = json.load(f)
    t0 = meta["in_tensors"]["tensor_0"]
    size = t0["Dim"]["size"]
    pitch = t0["Dim"]["pitch"]
    return (int(size[0]), int(size[1])), (int(pitch[0]), int(pitch[1]))


class YOLOv8OfficialClsDemo:
    def __init__(self, model_path):
        self.model_path = model_path
        (self.w, self.h), (self.pw, self.ph) = _read_input_pitch(model_path)
        self.model = BSNNLite(model_path)

    def preprocess(self, img):
        oh, ow = img.shape[:2]
        m = min(oh, ow)
        y0, x0 = (oh - m) // 2, (ow - m) // 2
        crop = img[y0:y0 + m, x0:x0 + m]
        resized = cv2.resize(crop, (self.w, self.h), interpolation=cv2.INTER_LINEAR)
        rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
        # Pack planar RGB with pitch_w alignment (224 -> pitch 256 on C1200)
        buf = np.zeros((3, self.ph, self.pw), dtype=np.uint8)
        buf[:, :self.h, :self.w] = rgb.transpose(2, 0, 1)
        return np.ascontiguousarray(buf, dtype=np.uint8)

    def run(self, image_path):
        img = cv2.imread(image_path)
        if img is None:
            return None
        inp = self.preprocess(img)
        _ = self.model.inference([inp])
        t0 = time.perf_counter()
        raw_outputs = self.model.inference([inp])
        print(f"-> bsnn model inference time : {(time.perf_counter() - t0) * 1000.0:.3f} ms")
        logits = np.asarray(raw_outputs[0], dtype=np.float32).reshape(-1)
        # Model outputs probabilities or logits; compute top-5 directly
        probs = logits if (np.min(logits) >= -1e-3 and abs(float(np.sum(logits)) - 1.0) < 0.05) else softmax(logits)
        top5 = np.argsort(-probs)[:5]
        return [(int(i), float(probs[i])) for i in top5]


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.normpath(os.path.join(base_dir, "../../../../../utils/py_utils/deploy")))
    from pybsnn_paths import resolve_model_dir, resolve_prebuild_asset

    parser = argparse.ArgumentParser(description="YOLOv8 Official PyBSNN Cls Demo")
    parser.add_argument("--model", default=resolve_model_dir(base_dir, "yolov8n-cls"))
    parser.add_argument("--image", default=resolve_prebuild_asset(base_dir, "bus.jpg"))
    args = parser.parse_args()

    print(f"Running YOLOv8 Official Cls Demo...\nModel: {args.model}\nImage: {args.image}")
    demo = YOLOv8OfficialClsDemo(args.model)
    top5 = demo.run(args.image)
    if top5 is None:
        sys.exit(1)
    for rank, (cid, score) in enumerate(top5):
        print(f" [{rank}] class_id={cid}  score={score:.4f}")


if __name__ == "__main__":
    main()
