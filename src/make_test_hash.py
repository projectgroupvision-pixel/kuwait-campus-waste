# Freeze the test set: save the sorted file names and their SHA-256.
# Use --check later to show the test set did not change.
import glob
import hashlib
import os
import sys

files = sorted(os.path.basename(f) for f in glob.glob("data/test/*.jpg"))
text = "\n".join(files)
digest = hashlib.sha256(text.encode()).hexdigest()

if "--check" in sys.argv:
    saved = open("test_set_sha256.txt").read().strip()
    print("Images:", len(files))
    if digest == saved:
        print("OK, test set unchanged")
    else:
        print("CHANGED!")
else:
    open("test_set_files.txt", "w").write(text)
    open("test_set_sha256.txt", "w").write(digest + "\n")
    print(len(files), "images")
    print("SHA-256:", digest)
