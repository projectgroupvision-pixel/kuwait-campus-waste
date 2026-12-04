# DATA CARD: KU Campus Waste v1.0 (December 4, 2026)

## 1. Summary
Two parts: (1) the public TACO dataset (1,500 images, 4,784 boxes) used for training and validation, and (2) 102 photos of waste that we took in Kuwait University cafeterias, used **only for testing**. Task: detect every waste item in a photo and give it one of 4 classes: `plastic`, `paper`, `metal_glass`, `other`.

## 2. Motivation and Task
- **Problem:** in campus cafeterias, people often throw recyclable items in the normal bin, and one table usually has many types of waste together.
- **Input:** one phone photo of a table, tray or bin.
- **Output:** a box around each waste item with its class and a confidence score.
- **Users:** students and cleaning staff who want to know which bin an item goes to.

## 3. Sources and Licenses
| Source | Images | Use | License |
|---|---|---|---|
| TACO (Proença & Simões, 2020), github.com/pedropro/TACO, annotations v1 | 1,500 | train (1,284) and validation (216) | CC BY 4.0 |
| Our photos, Kuwait University cafeterias | 102 | test only | Our own; shared with the instructor only |

## 4. Collection Process (our photos)
- **Who / device:** the three team members, using their own phone cameras (normal photo mode, no flash, no filters).
- **Where:** indoor cafeterias and food courts on campus, on tables and inside bins.
- **When:** November 18 to December 3, 2026, mostly in the morning (about 8 AM to 1 PM).
- **What we photographed:** real waste left by other people. We did not arrange items. Angles: from above, about 45°, and from the side.
- **Rules we used to reject photos:** blurry or very dark, object cut off by the frame, the same items photographed twice, drinks still being used, personal items (phones, mugs, bags), people in the photo. Photos that broke these rules were not used.

## 5. Composition and Statistics
**TACO after mapping to our 4 classes (boxes):**

| Class | Train | Validation |
|---|---|---|
| plastic | 1,788 | 325 |
| paper | 395 | 60 |
| metal_glass | 769 | 35 |
| other | 1,263 | 149 |
| **Total** | **4,215** | **569** |

**Cafeteria test set:** 102 images. Resolution 1200x1600 to 1932x2576 (most are portrait). Box counts come from `python src/count_labels.py`.

| Class | Boxes in test set |
|---|---|
| plastic | 118 |
| paper | 142 |
| metal_glass | 14 |
| other | 64 |
| **Total** | **338** (3.3 per image) |

The classes are not balanced: plastic and paper are common, metal and glass are rare in our cafeterias. So we report AP for each class, not only the average. `metal_glass` has only 14 boxes (target was 30), so its AP will be noisy; we report it as a limitation.

## 6. Labeling
- **Tool:** CVAT, rectangle boxes, 4 labels. Rules are in `LABELING_GUIDE.md` (e.g. used napkins = `other`, paper cup with plastic lid = `paper`, a pile of seed shells = one box).
- **Who:** we made draft boxes for all 102 images, then each member checks about 34 images and fixes wrong boxes. The file is `labels/instances_default.json`.
- **Quality check:** every image is checked by a team member, and unclear cases are decided together. SAM-assisted labeling will be compared with manual labeling on 30 separate images (IoU and time).
- **Time:** our proposal estimate of 6 hours was too low; we now expect about 10 hours for labeling and review. Each member writes down her real time.

## 7. Mapping TACO to Our Classes
| Our class | TACO categories |
|---|---|
| plastic | Clear plastic bottle, Other plastic bottle, Plastic bottle cap, Disposable plastic cup, Other plastic cup, Plastic lid, Other plastic, Plastic film, Six pack rings, Garbage bag, Other plastic wrapper, Single-use carrier bag, Polypropylene bag, Crisp packet, Spread tub, Tupperware, Disposable food container, Other plastic container, Plastic glooves, Plastic utensils, Squeezable tube, Plastic straw, Carded blister pack |
| paper | Paper cup, Paper bag, Plastified paper bag, Normal paper, Magazine paper, Wrapping paper, Paper straw, Corrugated carton, Drink carton, Egg carton, Meal carton, Other carton, Pizza box, Toilet tube |
| metal_glass | Drink can, Food Can, Aerosol, Aluminium foil, Aluminium blister pack, Metal bottle cap, Metal lid, Pop tab, Scrap metal, Glass bottle, Glass cup, Glass jar, Broken glass |
| other | Tissues, Food waste, Cigarette, Foam cup, Foam food container, Styrofoam piece, Battery, Rope & strings, Shoe, Unlabeled litter |

**Change from the proposal:** glass was merged with metal, because there were very few glass bottles in our cafeteria photos.

## 8. Preprocessing and Cleaning
- Photos were rotated to the correct orientation (phone EXIF) and saved as JPEG. No resizing.
- Faces of people in the background were blurred in 4 photos (KU_photo_002, 008, 009, 100).
- We checked for almost-same photos with `imagehash` (pHash): no two test photos were too similar (distance ≤ 10).

## 9. Splits and Leakage Control
- **Train / validation:** TACO split by batch (folder), not by random image, so photos taken in the same place stay in one split. Validation = `batch_4` and `batch_7` (216 images, 14%).
- **Test:** only our cafeteria photos. They come from a different source than TACO, so no test image can appear in training.
- **Frozen on December 4, 2026:** 102 images. File list in `test_set_files.txt`.
- **SHA-256:** `429ea94ce153fb3c932dc96e02a62d541a8b9a8d70311c6f1f7850e8b50e1a36`
- If we add cafeteria photos for training later (fallback plan), they will be taken on different days from the test photos.

## 10. Known Gaps and Biases
- Most bags and cups come from a few campus shops (Canteen, PICK, Costa), so the model may learn the logos.
- Very few glass items and few metal items (cans, foil).
- Only daytime indoor photos; no outdoor bins.
- Many photos are inside dark bins, where objects are small and hard to see.
- TACO is mostly outdoor litter on the ground, different from indoor cafeteria tables (this is the biggest difference between train and test).

## 11. Privacy, Consent, and Ethics
- We pointed the camera at the waste, not at people.
- We avoided people; the few people in the background were blurred.
- Some receipts and handwritten notes appear in bins; they contain no names that can be read.

## 12. Intended Use and Limits
- **Good for:** testing waste detectors on indoor campus cafeteria scenes in daylight.
- **Not for:** outdoor litter, night photos, or as proof of how waste should be sorted under Kuwait regulations.

## 13. Access and Versioning
- TACO: run `git clone https://github.com/pedropro/TACO.git`, then `python src/prepare_taco.py`.
- Test photos: not public (privacy). We share them with the instructor directly.
- Version 1.0, December 4, 2026.
