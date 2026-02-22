from astroquery.skyview import SkyView
from astropy.coordinates import SkyCoord
import astropy.units as u
import os

os.makedirs("data", exist_ok=True)

# Pick sky positions that are well inside SDSS coverage
positions = [
    SkyCoord(ra=180.0*u.deg, dec=0.0*u.deg, frame="icrs"),
    SkyCoord(ra=150.0*u.deg, dec=2.0*u.deg, frame="icrs"),
    SkyCoord(ra=200.0*u.deg, dec=10.0*u.deg, frame="icrs"),
]

for i, pos in enumerate(positions):
    print(f"Downloading SDSS image for position {i}...")

    images = SkyView.get_images(
        position=pos,
        survey=["SDSSg"],   # SDSS g-band
        width=0.1*u.deg,
        height=0.1*u.deg
    )

    if images:
        hdu = images[0][0]
        out = f"data/image_{i}.fits"
        hdu.writeto(out, overwrite=True)
        print(f"Saved {out}")
    else:
        print("No image returned for this position.")

print("Done.")
