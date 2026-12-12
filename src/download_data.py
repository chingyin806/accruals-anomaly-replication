"""Download French Data Library files used in this project.

Sources (Kenneth R. French Data Library, Dartmouth):
- Portfolios Formed on Accruals (AC/B)
- Fama/French 3 Factors (monthly)
- Fama/French Momentum Factor (monthly, Week 2)

Usage: python3 src/download_data.py [filename-substring ...]
With no arguments all files are downloaded; otherwise only files whose
name contains one of the given substrings (e.g. Momentum).
"""
from pathlib import Path
import hashlib
import sys
import urllib.request
import zipfile

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
FILES = {
    "Portfolios_Formed_on_AC_CSV.zip": "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/Portfolios_Formed_on_AC_CSV.zip",
    "F-F_Research_Data_Factors_CSV.zip": "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip",
    "F-F_Momentum_Factor_CSV.zip": "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Momentum_Factor_CSV.zip",
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    filters = sys.argv[1:]
    items = [(n, u) for n, u in FILES.items()
             if not filters or any(f in n for f in filters)]
    if not items:
        raise SystemExit(f"No file matches {filters}; known: {list(FILES)}")
    for name, url in items:
        dest = DATA_DIR / name
        print(f"Downloading {url}")
        urllib.request.urlretrieve(url, dest)
        with zipfile.ZipFile(dest) as zf:
            zf.extractall(DATA_DIR)
        print(f"  {name}: sha256={sha256(dest)}")


if __name__ == "__main__":
    main()
