import os.path
from pathlib import Path
import shutil
import datetime



def find_direct(direct, filename):
    target = direct / filename
    stem = target.stem
    suffix = target.suffix
    n = 1
    while target.exists():
        target = direct/f"{stem}_{n}{suffix}"
        n += 1
    return target


src_folder = "../Downloads/test"
orig_date = datetime.datetime(2026,12,18) # Enter any time

root = Path(src_folder)

all_files = [f for f in root.rglob("*")
             if f.is_file()
             and not any(part.startswith("__backup__") for part in f.relative_to(root).parts[:-1])
             and datetime.datetime.fromtimestamp(os.path.getmtime(f)) > orig_date]

for i, file in enumerate(all_files):
    rel = file.relative_to(root) # strip part of file directory exluding the root
    dest_dir = root/"__backup__"/rel.parent
    # this maintains folder's original structure, within the root/backup
    dest_dir.mkdir(parents=True, exist_ok=True)
    loc = find_direct(dest_dir, file.name)
    shutil.copy(str(file), str(loc))
