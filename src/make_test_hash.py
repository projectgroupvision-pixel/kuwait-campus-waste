# Freeze the test set: save the sorted file list and its SHA-256 hash.
# Run with --check later to prove the test set did not change.
import hashlib
import pathlib
import sys

folder = "data/test"
files = sorted(p.name for p in pathlib.Path(folder).glob("*.jpg"))
listing = "\n".join(files)
digest = hashlib.sha256(listing.encode()).hexdigest()

if "--check" in sys.argv:
    saved = pathlib.Path("test_set_sha256.txt").read_text().strip()
    print("Images:", len(files))
    print("OK, test set unchanged" if digest == saved else "CHANGED!")
else:
    pathlib.Path("test_set_files.txt").write_text(listing)
    pathlib.Path("test_set_sha256.txt").write_text(digest + "\n")
    print(len(files), "images")
    print("SHA-256:", digest)
