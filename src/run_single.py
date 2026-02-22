import glob
import time
import sys
import os

sys.path.append(os.path.dirname(__file__))
from process_image import process_image

files = glob.glob("data/*.fits")

start = time.time()
counts = []
for f in files:
    c = process_image(f)
    counts.append(c)

elapsed = time.time() - start
print("Single-thread time:", elapsed)
print("Star counts:", counts)
