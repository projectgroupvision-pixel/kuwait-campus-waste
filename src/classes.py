# Our 4 waste classes and how TACO categories map to them.
# Glass was merged into metal (too few glass items in cafeteria photos).

CLASSES = ["plastic", "paper", "metal_glass", "other"]

TACO_TO_OURS = {
    # plastic
    "Clear plastic bottle": "plastic", "Other plastic bottle": "plastic",
    "Plastic bottle cap": "plastic", "Disposable plastic cup": "plastic",
    "Other plastic cup": "plastic", "Plastic lid": "plastic",
    "Other plastic": "plastic", "Plastic film": "plastic",
    "Six pack rings": "plastic", "Garbage bag": "plastic",
    "Other plastic wrapper": "plastic", "Single-use carrier bag": "plastic",
    "Polypropylene bag": "plastic", "Crisp packet": "plastic",
    "Spread tub": "plastic", "Tupperware": "plastic",
    "Disposable food container": "plastic", "Other plastic container": "plastic",
    "Plastic glooves": "plastic", "Plastic utensils": "plastic",
    "Squeezable tube": "plastic", "Plastic straw": "plastic",
    "Carded blister pack": "plastic",
    # paper and cardboard
    "Paper cup": "paper", "Paper bag": "paper", "Plastified paper bag": "paper",
    "Normal paper": "paper", "Magazine paper": "paper",
    "Wrapping paper": "paper", "Paper straw": "paper",
    "Corrugated carton": "paper", "Drink carton": "paper",
    "Egg carton": "paper", "Meal carton": "paper", "Other carton": "paper",
    "Pizza box": "paper", "Toilet tube": "paper",
    # metal and glass
    "Drink can": "metal_glass", "Food Can": "metal_glass",
    "Aerosol": "metal_glass", "Aluminium foil": "metal_glass",
    "Aluminium blister pack": "metal_glass", "Metal bottle cap": "metal_glass",
    "Metal lid": "metal_glass", "Pop tab": "metal_glass",
    "Scrap metal": "metal_glass", "Glass bottle": "metal_glass",
    "Glass cup": "metal_glass", "Glass jar": "metal_glass",
    "Broken glass": "metal_glass",
    # other waste (not recyclable or mixed)
    "Tissues": "other", "Food waste": "other", "Cigarette": "other",
    "Foam cup": "other", "Foam food container": "other",
    "Styrofoam piece": "other", "Battery": "other",
    "Rope & strings": "other", "Shoe": "other", "Unlabeled litter": "other",
}
