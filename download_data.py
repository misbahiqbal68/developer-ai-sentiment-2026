"""Download the official 2026 survey file and verify its checksum."""
import hashlib
import urllib.request
from pathlib import Path

URL = ("https://media.githubusercontent.com/media/StackExchange/Survey/main/"
       "packages/archive/2026/survey_results_public.csv")
SHA256 = "ad520b4d5d71f240141e63f0d6f81a3b1898cbdc69efe9ea985496533b15fc2c"
DEST = Path(__file__).parent / "data" / "survey_results_public.csv"


def checksum(path):
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


if __name__ == "__main__":
    DEST.parent.mkdir(exist_ok=True)
    if not DEST.exists():
        print("Downloading about 122 MB...")
        part = DEST.with_suffix(".part")
        urllib.request.urlretrieve(URL, part)
        part.replace(DEST)
    if checksum(DEST) != SHA256:
        raise SystemExit("Checksum mismatch: the file changed or the download is incomplete.")
    print("Data verified:", DEST)
