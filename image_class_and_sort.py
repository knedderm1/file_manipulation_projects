from pathlib import Path
from PIL import Image
from transformers import pipeline
import shutil

# Classifies images with a pre-built PyTorch ML model, and renames them
def find_direct(direct, filename):
    target = direct/filename
    stem = target.stem
    suffix = target.suffix
    n = 1
    while target.exists():
        target = direct / f"{stem}_{n}{suffix}"
        n += 1
    return target

labels = ["beach", "food", "screenshot", "pets", "people", "documents"]
photo_extensions = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".tif", ".tiff", ".webp"}

clf = pipeline("zero-shot-image-classification",
               model="openai/clip-vit-base-patch32")

src = "./test_ML"
root = Path(src)

files = [f for f in root.rglob("*")
         if f.is_file()
         and f.suffix in photo_extensions]

for file in files:
    with Image.open(file) as img:
        img = img.convert("RGB")
        result = clf(img, candidate_labels = labels)

    best = result[0] # Name it after the highest result
    new_name = f"{best['label']}{file.suffix}"
    new = find_direct(root, new_name)
    shutil.move(str(file), str(new))

# Note these exist too:
# p.rename(p.with_name("2026-03-14_001.jpg"))     # new full name, same folder
# p.rename(p.with_stem("vacation"))               # change name, keep extension (Python 3.9+)
# p.rename(p.with_suffix(".jpeg"))