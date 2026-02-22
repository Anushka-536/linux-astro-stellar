import glob
import time
import sys
import os
from concurrent.futures import ProcessPoolExecutor

# Add src to path
sys.path.append(os.path.dirname(__file__))
from process_image import process_image

files = glob.glob("data/*.fits")

start = time.time()
with ProcessPoolExecutor(max_workers=4) as ex:
    counts = list(ex.map(process_image, files))

elapsed = time.time() - start
print("Processes time:", elapsed)
print("Star counts:", counts)
