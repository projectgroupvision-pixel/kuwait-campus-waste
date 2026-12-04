# Download only the TACO validation images (we do not need train images
# for the zero-shot and trivial baselines).
import json
import os
import requests

val = json.load(open("data/taco_val.json"))

for i, img in enumerate(val["images"]):
    path = os.path.join("data/taco_images", img["file_name"])
    if os.path.exists(path):
        continue
    os.makedirs(os.path.dirname(path), exist_ok=True)
    r = requests.get(img["flickr_url"], timeout=60)
    if r.status_code != 200:            # some old links are dead
        print("FAILED", img["file_name"])
        continue
    open(path, "wb").write(r.content)
    print(f"{i + 1}/{len(val['images'])}", path)

print("Done")
