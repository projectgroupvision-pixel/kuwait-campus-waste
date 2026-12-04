# Compute mAP with the official COCO tool (pycocotools).
import json
import numpy as np
from pycocotools.coco import COCO
from pycocotools.cocoeval import COCOeval
from classes import CLASSES


def evaluate(gt_file, predictions, out_file):
    """predictions: list of dicts {image_id, category_id, bbox [x,y,w,h], score}"""
    json.dump(predictions, open(out_file, "w"))
    gt = COCO(gt_file)
    dt = gt.loadRes(out_file)
    E = COCOeval(gt, dt, "bbox")
    E.evaluate()
    E.accumulate()
    E.summarize()

    # precision array: [iou, recall, class, area, maxDets]
    # iou index 0 = IoU 0.5, area 0 = all, maxDets 2 = 100 boxes
    p = E.eval["precision"][0, :, :, 0, 2]
    results = {"mAP@0.5": E.stats[1], "mAP@0.5:0.95": E.stats[0]}
    for k, name in enumerate(CLASSES):
        ap = p[:, k]
        results[f"AP@0.5 {name}"] = ap[ap > -1].mean() if (ap > -1).any() else 0.0

    print("\nResults")
    for key, value in results.items():
        print(f"  {key:22s} {max(value, 0):.3f}")
    return results
