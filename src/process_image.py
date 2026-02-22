import os
import numpy as np
from astropy.io import fits
from PIL import Image

def process_image(path, outdir="output", threshold_sigma=3.0):
    os.makedirs(outdir, exist_ok=True)

    with fits.open(path) as hdul:
        data = hdul[0].data.astype(float)

    data = np.nan_to_num(data)

    mean, std = np.mean(data), np.std(data)
    mask = data > (mean + threshold_sigma * std)  # simple star detection

    # Save normalized image for visualization
    norm = (data - data.min()) / (data.max() - data.min() + 1e-8)
    img = Image.fromarray((norm * 255).astype(np.uint8))
    out_img = os.path.join(outdir, os.path.basename(path) + ".png")
    img.save(out_img)

    # Return a simple stellar density proxy (count of bright pixels)
    return int(mask.sum())
