"""Make the 360px card thumbnails in img/t/ for every product picture in img/.
Run after adding or replacing a product picture:  python3 tools/thumbs.py
A picture with no thumbnail still shows: the card falls back to the full picture."""
import glob, os, pathlib
from PIL import Image
root = pathlib.Path(__file__).resolve().parent.parent
(root / "img" / "t").mkdir(exist_ok=True)
for f in glob.glob(str(root / "img" / "*.webp")):
    im = Image.open(f)
    im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
    im.thumbnail((360, 360), Image.LANCZOS)
    im.save(root / "img" / "t" / os.path.basename(f), "WEBP", quality=74, method=6)
