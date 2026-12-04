# Campus Waste Sorting at Kuwait University

CpE 433 Computer Vision, Fall 2026, Kuwait University.
Team: Hadeel Alrashidi, Shahad Alharbi, Maryam Alharbi.

We detect waste items in photos of cafeteria tables and bins and sort them into 4 classes:
`plastic`, `paper`, `metal_glass`, `other`.

- Train / validation: TACO dataset (mapped to our 4 classes, split by batch)
- Test: 102 photos we took in KU cafeterias (frozen, see below)

## Files

| File | What it does |
|---|---|
| `src/classes.py` | our 4 classes and the TACO -> our class mapping |
| `src/prepare_taco.py` | makes `data/taco_train.json` and `data/taco_val.json` |
| `src/evaluate.py` | mAP@0.5, mAP@0.5:0.95 and AP per class (pycocotools) |
| `src/baseline_trivial.py` | trivial baseline: one box = whole image, most common class |
| `src/download_val.py` | downloads the 216 TACO validation images |
| `src/baseline_owlvit.py` | pretrained baseline: OWL-ViT zero-shot with text prompts |
| `src/count_labels.py` | counts labeled boxes per class (CVAT export) |
| `src/make_test_hash.py` | saves the test file list + SHA-256, `--check` verifies it |
| `notebooks/milestone_baselines.ipynb` | runs everything on Google Colab |
| `DATA_CARD.md` | data card |
| `LABELING_GUIDE.md` | our labeling rules for CVAT |

## How to run (Colab, GPU)

Open `notebooks/milestone_baselines.ipynb` in Colab, or:

```bash
git clone https://github.com/projectgroupvision-pixel/kuwait-campus-waste.git
cd kuwait-campus-waste
pip install -r requirements.txt   # Colab: only adds pycocotools
git clone --depth 1 https://github.com/pedropro/TACO.git

python src/prepare_taco.py        # map TACO to 4 classes, split train/val
python src/baseline_trivial.py    # trivial baseline on validation
python src/download_val.py        # get the validation images
python src/baseline_owlvit.py     # OWL-ViT baseline on validation
```

## Frozen test set

- 102 images: `KU_photo_001.jpg` ... `KU_photo_102.jpg` (list in `test_set_files.txt`)
- SHA-256 of the sorted file list: `429ea94ce153fb3c932dc96e02a62d541a8b9a8d70311c6f1f7850e8b50e1a36`
- The photos are not in this repo (privacy). They are in a Google Drive folder shared with the instructor.
- Check: put the photos in `data/test/`, then run `python src/make_test_hash.py --check`

We do not use the test set until the final evaluation.

## Baseline results (TACO validation, 216 images, 569 boxes)

| Model | mAP@0.5 | mAP@0.5:0.95 |
|---|---|---|
| Trivial (whole image, "plastic") | 0.000 | 0.000 |
| OWL-ViT base-patch32, zero-shot | 0.073 | 0.054 |

OWL-ViT AP@0.5 per class: plastic 0.116, paper 0.065, metal_glass 0.109, other 0.004
(Colab T4 GPU, about 2 minutes).
