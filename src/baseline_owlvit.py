# Pretrained baseline: OWL-ViT (zero-shot, we do not train it).
# We give it text like "a plastic bottle" and it finds boxes for it.
import json
import os
import torch
from PIL import Image, ImageOps
from transformers import OwlViTProcessor, OwlViTForObjectDetection
from classes import CLASSES
from evaluate import evaluate

# text prompts for each class
PROMPTS = {
    "plastic": ["a plastic bottle", "a plastic bag", "a plastic cup",
                "a plastic wrapper", "a plastic lid"],
    "paper": ["a paper bag", "a paper cup", "a cardboard box", "a piece of paper"],
    "metal_glass": ["a metal can", "aluminium foil", "a glass bottle"],
    "other": ["a used tissue", "food waste", "a cigarette butt", "a styrofoam piece"],
}

# one list of all prompts, and the class id of each prompt
queries = []
query_class = []
for name in PROMPTS:
    for text in PROMPTS[name]:
        queries.append(text)
        query_class.append(CLASSES.index(name) + 1)

# load the model (GPU if we have one)
device = "cuda" if torch.cuda.is_available() else "cpu"
processor = OwlViTProcessor.from_pretrained("google/owlvit-base-patch32")
model = OwlViTForObjectDetection.from_pretrained("google/owlvit-base-patch32").to(device)


def load_image(path, w, h):
    img = Image.open(path)
    if img.size != (w, h):       # photo is rotated, fix it
        img = ImageOps.exif_transpose(img)
    return img.convert("RGB")


def detect(img, threshold=0.05):
    inputs = processor(text=[queries], images=img, return_tensors="pt").to(device)
    with torch.no_grad():
        outputs = model(**inputs)
    size = torch.tensor([[img.height, img.width]]).to(device)
    result = processor.image_processor.post_process_object_detection(
        outputs, threshold=threshold, target_sizes=size)[0]
    return result["boxes"].cpu(), result["scores"].cpu(), result["labels"].cpu()


if __name__ == "__main__":
    val = json.load(open("data/taco_val.json"))
    predictions = []

    for info in val["images"]:
        path = "data/taco_images/" + info["file_name"]
        if not os.path.exists(path):     # image did not download
            continue
        img = load_image(path, info["width"], info["height"])
        boxes, scores, labels = detect(img)

        # keep the 100 best boxes (COCO uses max 100)
        best = scores.argsort(descending=True)[:100]
        for k in best:
            x1, y1, x2, y2 = boxes[k].tolist()
            predictions.append({"image_id": info["id"],
                                "category_id": query_class[labels[k]],
                                "bbox": [x1, y1, x2 - x1, y2 - y1],   # COCO box = x, y, w, h
                                "score": float(scores[k])})
        print(info["file_name"], len(best), "boxes")

    evaluate("data/taco_val.json", predictions, "results/owlvit_val.json")
