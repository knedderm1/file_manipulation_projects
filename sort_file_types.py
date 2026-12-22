import shutil
from pathlib import Path

def dest_directory(direct, filename):
    n = 1
    target = direct/filename
    stem = target.stem
    suffix = target.suffix

    while target.exists():
        target = direct/f"{stem}_{n}{suffix}"
        n+=1
    return target

source_folder = "../Downloads/gis_test"

photo_extensions = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".tif", ".tiff", ".webp"}

docs = {".dox", ".pdf"}



root = Path(source_folder)

files = [i for i in root.rglob("*")
       if i.is_file()
       and not any(part.startswith("__photos__")
                   or part.startswith("__docs__")
                   or part.startswith("__other__")
                   for part in i.relative_to(root).parts[:-1])]

for i, file in enumerate(files):
    src = ""
    move = ""
    if file.suffix.lower() in photo_extensions:
        src = root/"__photos__"
        move = dest_directory(src, file.name)
    elif file.suffix.lower() in docs:
        src = root/"__docs__"
        move = dest_directory(src, file.name)
    else:
        src = root/"__other__"
        move = dest_directory(src, file.name)

    if len(str(src)) > 0 and len(str(move)) > 0:
        src.mkdir(parents=True, exist_ok=True)
        shutil.move(str(file), str(move))
