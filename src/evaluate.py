# Compute mAP with the official COCO tool (pycocotools).
import json
from pycocotools.coco import COCO
from pycocotools.cocoeval import COCOeval
from classes import CLASSES


def run_coco(gt, dt, class_ids):
    E = COCOeval(gt, dt, "bbox")
    E.params.catIds = class_ids      # which classes to score
    E.evaluate()
    E.accumulate()
    E.summarize()
    return E.stats                   # stats[0] = mAP@0.5:0.95, stats[1] = mAP@0.5


def evaluate(gt_file, predictions, out_file):
    # save predictions, then load them with the true labels
    json.dump(predictions, open(out_file, "w"))
    gt = COCO(gt_file)
    dt = gt.loadRes(out_file)

    # all classes together
    stats = run_coco(gt, dt, [1, 2, 3, 4])
    results = {"mAP@0.5": stats[1], "mAP@0.5:0.95": stats[0]}

    # one class at a time
    for i, name in enumerate(CLASSES):
        stats = run_coco(gt, dt, [i + 1])
        results["AP@0.5 " + name] = stats[1]

    print("\nResults")
    for key, value in results.items():
        print(f"  {key:22s} {max(value, 0):.3f}")
    return results
