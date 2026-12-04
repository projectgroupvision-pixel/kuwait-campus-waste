# Count labeled objects per class in a COCO file
# (CVAT export "COCO 1.0" -> instances_default.json).
import json
import sys
from collections import Counter

path = sys.argv[1] if len(sys.argv) > 1 else "labels/instances_default.json"
data = json.load(open(path))

names = {c["id"]: c["name"] for c in data["categories"]}
count = Counter(names[a["category_id"]] for a in data["annotations"])
used = {a["image_id"] for a in data["annotations"]}

print(f"Images: {len(data['images'])}  (with at least one box: {len(used)})")
print(f"Boxes:  {len(data['annotations'])}")
print(f"Boxes per image: {len(data['annotations']) / len(data['images']):.1f}\n")
for name in names.values():
    note = "" if count[name] >= 30 else "   <-- fewer than 30"
    print(f"  {name:12s} {count[name]:4d}{note}")
