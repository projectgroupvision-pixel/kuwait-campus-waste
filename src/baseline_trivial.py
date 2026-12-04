# Trivial baseline: one box around the whole image,
# labeled with the most common class in the training set.
import json
from collections import Counter
from classes import CLASSES
from evaluate import evaluate

train = json.load(open("data/taco_train.json"))
val = json.load(open("data/taco_val.json"))

# most common class in training
count = Counter(a["category_id"] for a in train["annotations"])
majority = count.most_common(1)[0][0]
print("Most common class:", CLASSES[majority - 1])

predictions = []
for img in val["images"]:
    predictions.append({"image_id": img["id"], "category_id": majority,
                        "bbox": [0, 0, img["width"], img["height"]], "score": 1.0})

evaluate("data/taco_val.json", predictions, "results/trivial_val.json")
