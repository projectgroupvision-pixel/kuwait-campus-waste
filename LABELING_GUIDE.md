# Labeling Guide (CVAT)

We label the 102 cafeteria test photos with bounding boxes in CVAT.

## Labels

Use exactly these 4 label names in CVAT:

| Label | What goes in it |
|---|---|
| `plastic` | plastic bottles, plastic cups and lids, plastic bags (e.g. Canteen, Trolley bags), snack and chocolate wrappers, plastic spoons and forks, straws, clear food boxes |
| `paper` | paper cups, paper bags, cardboard boxes, food trays made of cardboard, juice cartons (Tetra Pak), receipts, paper wrapping sheets |
| `metal_glass` | drink cans, aluminium foil, aluminium trays, metal caps, glass bottles and jars |
| `other` | used tissues and napkins, food leftovers, seed shells, foam (styrofoam), cigarette butts, anything mixed or unclear |

## Rules

1. Draw one box for each separate object. The box should touch the object edges.
2. Label an object if at least half of it is visible. Skip it if it is smaller than about 20 x 20 pixels.
3. Partly hidden objects (under a bag, inside a bin) still get a box around the visible part.
4. A cup with its lid on = one box, labeled by the cup material. A lid lying alone = its own box.
5. Paper cup with a plastic lid on it = `paper`.
6. Napkins and tissues = `other` (used napkins are not recycled).
7. Many tiny items in one pile (seed shells, wooden stirrers) = one box around the pile.
8. Do NOT label: trays that go back to the kitchen, tables, chairs, bins, bin liners, personal items.
9. If you are not sure about the material, use `other` and write the file name in our group chat.

## Steps

1. Draft boxes for all 102 photos are in `labels/instances_default.json` (COCO 1.0).
2. In CVAT: create a task with the 4 labels above (Rectangle), add the photos, then Actions > Upload annotations > COCO 1.0 > choose `instances_default.json`.
3. Each member checks her part: Hadeel 001-034, Shahad 035-068, Maryam 069-102. Fix any box that is wrong, add missing objects, delete extra boxes.
4. Export: Actions > Export task dataset > COCO 1.0. Replace `labels/instances_default.json` with the new file.
5. Run `python src/count_labels.py` to get the count per class.
