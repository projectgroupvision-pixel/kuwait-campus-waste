# Read TACO, change its 60 categories to our 4 classes,
# and split it into train and validation.
import json
from collections import Counter
from classes import CLASSES, TACO_TO_OURS

taco = json.load(open("TACO/data/annotations.json"))

# TACO category id -> our class id
cat_name = {c["id"]: c["name"] for c in taco["categories"]}
to_ours = {}
for cid, name in cat_name.items():
    if name not in TACO_TO_OURS:
        print("Not mapped, sent to other:", name)
    to_ours[cid] = CLASSES.index(TACO_TO_OURS.get(name, "other")) + 1  # ids start at 1

# Split by batch (folder), so photos of the same place stay together.
VAL_BATCHES = ["batch_4", "batch_7"]

def batch_of(img):
    return img["file_name"].split("/")[0]

splits = {"train": [], "val": []}
for img in taco["images"]:
    name = "val" if batch_of(img) in VAL_BATCHES else "train"
    splits[name].append(img)

for name, images in splits.items():
    ids = {img["id"] for img in images}
    anns = []
    for a in taco["annotations"]:
        if a["image_id"] in ids:
            x, y, w, h = a["bbox"]
            anns.append({"id": a["id"], "image_id": a["image_id"], "bbox": [x, y, w, h],
                         "area": w * h, "iscrowd": 0,
                         "category_id": to_ours[a["category_id"]]})
    out = {"images": images, "annotations": anns,
           "categories": [{"id": i + 1, "name": c} for i, c in enumerate(CLASSES)]}
    json.dump(out, open(f"data/taco_{name}.json", "w"))

    count = Counter(CLASSES[a["category_id"] - 1] for a in anns)
    print(f"{name}: {len(images)} images, {len(anns)} boxes")
    for c in CLASSES:
        print(f"   {c:12s} {count[c]}")
