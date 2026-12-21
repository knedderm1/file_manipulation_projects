import shutil
from PIL import Image
from pathlib import Path
from hashlib import sha256


def dest_dir(direct, filename):
    target = direct / filename
    stem = target.stem
    suffix = target.suffix
    n = 1
    while target.exists():
        target = direct / f"{stem}_{n}{suffix}"
        n += 1
    return target




source_folder = "./test_dup_folder"

photo_extensions = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".tif", ".tiff", ".webp"}

root = Path(source_folder)

files = [f for f in root.rglob("*")
         if f.is_file()
         and f.suffix.lower() in photo_extensions
         and not any(part.startswith("__duplicates_found__") for part in f.relative_to(root).parts[:-1])]

total = len(files)

file_dict = {}

for i, file in enumerate(files, start=1):
    img = Image.open(file)
    m = sha256(img.tobytes() + str(img.size).encode() + img.mode.encode())
    img.close()
    if file_dict.get(m.hexdigest()) == 1:
        dest_dire = root / "__duplicates_found__"
        loc = dest_dir(dest_dire, file.name)
        dest_dire.mkdir(parents=True, exist_ok=True)
        shutil.move(str(file), str(loc))
    else:
        file_dict[m.hexdigest()] = 1




