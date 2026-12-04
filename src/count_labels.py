# Count our labeled boxes for each class.
# Input: the CVAT export (COCO 1.0) file instances_default.json
import json
import sys

path = "labels/instances_default.json"
if len(sys.argv) > 1:
    path = sys.argv[1]
data = json.load(open(path))

# class id -> class name
names = {}
for c in data["categories"]:
    names[c["id"]] = c["name"]

# count boxes per class
count = {}
for name in names.values():
    count[name] = 0
for a in data["annotations"]:
    count[names[a["category_id"]]] += 1

print("Images:", len(data["images"]))
print("Boxes: ", len(data["annotations"]))
for name in count:
    if count[name] < 30:
        print(f"  {name:12s} {count[name]:4d}   <-- less than 30")
    else:
        print(f"  {name:12s} {count[name]:4d}")
