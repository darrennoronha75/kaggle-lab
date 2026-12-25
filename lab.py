"""Small helper for this repo.

python lab.py data <slug>   download and unzip its data into <slug>/data
"""
import argparse
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def data(slug: str) -> None:
    if not (ROOT / slug).is_dir():
        sys.exit(f"No folder {slug}.")
    if shutil.which("kaggle") is None:
        sys.exit("kaggle command not found. Activate .venv and run: pip install -r requirements.txt")
    folder = ROOT / slug / "data"
    folder.mkdir(exist_ok=True)
    result = subprocess.run(["kaggle", "competitions", "download", slug, "-p", str(folder)])
    if result.returncode != 0:
        sys.exit("Download failed. Are you logged in, and have you accepted the rules on the competition page?")
    for archive in folder.glob("*.zip"):
        with zipfile.ZipFile(archive) as z:
            z.extractall(folder)
        archive.unlink()
    print("Files:", ", ".join(sorted(p.name for p in folder.iterdir())))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["data"])
    parser.add_argument("slug")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", args.slug):
        sys.exit("Use the slug from the competition URL, e.g. titanic")
    data(args.slug)
