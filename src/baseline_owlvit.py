# Pretrained baseline: OWL-ViT zero-shot detection (no training on our data).
# We give it text prompts, and it returns boxes for them.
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

queries, query_class = [], []
for cls, texts in PROMPTS.items():
    for t in texts:
        queries.append(t)
        query_class.append(CLASSES.index(cls) + 1)

device = "cuda" if torch.cuda.is_available() else "cpu"
processor = OwlViTProcessor.from_pretrained("google/owlvit-base-patch32")
model = OwlViTForObjectDetection.from_pretrained("google/owlvit-base-patch32").to(device)
model.eval()


def load_image(path, w, h):
    img = Image.open(path)
    if img.size != (w, h):          # some TACO photos need rotation
        img = ImageOps.exif_transpose(img)
    return img.convert("RGB")


def detect(img, threshold=0.05):
    inputs = processor(text=[queries], images=img, return_tensors="pt").to(device)
    with torch.no_grad():
        outputs = model(**inputs)
    size = torch.tensor([[img.height, img.width]]).to(device)
    r = processor.image_processor.post_process_object_detection(
        outputs, threshold=threshold, target_sizes=size)[0]
    return r["boxes"].cpu(), r["scores"].cpu(), r["labels"].cpu()


if __name__ == "__main__":
    val = json.load(open("data/taco_val.json"))
    predictions = []
    for i, info in enumerate(val["images"]):
        if not os.path.exists("data/taco_images/" + info["file_name"]):
            print("missing", info["file_name"])   # counts as no detections
            continue
        img = load_image("data/taco_images/" + info["file_name"],
                         info["width"], info["height"])
        boxes, scores, labels = detect(img)

        # keep the 100 best boxes (COCO limit)
        order = scores.argsort(descending=True)[:100]
        for k in order:
            x1, y1, x2, y2 = boxes[k].tolist()
            predictions.append({"image_id": info["id"],
                                "category_id": query_class[labels[k]],
                                "bbox": [x1, y1, x2 - x1, y2 - y1],
                                "score": float(scores[k])})
        print(f"{i + 1}/{len(val['images'])}")

    evaluate("data/taco_val.json", predictions, "results/owlvit_val.json")
