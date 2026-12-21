import shutil
from PIL import Image
from pathlib import Path
from hashlib import sha256

# Given a directory of images, this file hashes all images, identifying duplicate hash
# and separating duplicates to a unique folder

# If a file name already exists in the new directory, repeatedly iterate n until valid
def dest_dir(direct, filename):
    target = direct / filename
    stem = target.stem
    suffix = target.suffix
    n = 1
    while target.exists():
        target = direct / f"{stem}_{n}{suffix}"
        n += 1
    return target



# Where you want to check files
source_folder = "./test_dup_folder"

# File types to check for
photo_extensions = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".tif", ".tiff", ".webp"}

root = Path(source_folder)

# iterator for all files, only checking those of the right type and NOT in the duplicates folder
files = [f for f in root.rglob("*")
         if f.is_file()
         and f.suffix.lower() in photo_extensions
         and not any(part.startswith("__duplicates_found__") for part in f.relative_to(root).parts[:-1])]

total = len(files)

# store hashes here
file_dict = {}


for i, file in enumerate(files, start=1):
    # hash file based on the image (not the filename)
    img = Image.open(file)
    m = sha256(img.tobytes() + str(img.size).encode() + img.mode.encode())
    img.close()
    if file_dict.get(m.hexdigest()) == 1:
        # move to the duplicate directory if hash is already found
        dest_dire = root / "__duplicates_found__"
        loc = dest_dir(dest_dire, file.name)
        # create the new directory if it doesnt exist yet
        dest_dire.mkdir(parents=True, exist_ok=True)
        shutil.move(str(file), str(loc))
    else:
        file_dict[m.hexdigest()] = 1 # set the hash to found




