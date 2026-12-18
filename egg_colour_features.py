# Measures the mean colour (CIE Lab) of the egg in each preview and adds it to manifest.js.
# The scorer uses it to pick the most typical eggs of each category as references.
import glob, os, json
import numpy as np
from PIL import Image, ImageCms
HERE = os.path.dirname(os.path.abspath(__file__))
srgb = ImageCms.createProfile("sRGB"); lab = ImageCms.createProfile("LAB")
tf = ImageCms.buildTransformFromOpenProfiles(srgb, lab, "RGB", "LAB")
def feat(path):
    im = Image.open(path).convert("RGB"); im.thumbnail((240, 240))
    w, h = im.size; im = im.crop((int(w*.15), int(h*.1), int(w*.85), int(h*.9)))  # central area
    hsv = np.asarray(im.convert("HSV")).astype(float) / 255
    L = np.asarray(ImageCms.applyTransform(im, tf)).astype(float)
    mask = (hsv[..., 1] > .30) | (hsv[..., 2] < .35)   # egg = saturated or dark; tube/background = pale grey
    if mask.sum() < 50: mask = np.ones(mask.shape, bool)
    l = L[..., 0][mask].mean() * 100 / 255
    a = ((L[..., 1][mask] + 128) % 256 - 128).mean()  # PIL stores Lab a/b as signed bytes
    b = ((L[..., 2][mask] + 128) % 256 - 128).mean()
    return [round(l, 1), round(a, 1), round(b, 1)]
src = open(os.path.join(HERE, "manifest.js")).read()
man = json.loads(src[src.index("["): src.rindex("]") + 1])
for m in man:
    p = os.path.join(HERE, "previews", os.path.splitext(m["f"])[0] + ".jpg")
    if os.path.exists(p): m["lab"] = feat(p)
open(os.path.join(HERE, "manifest.js"), "w").write("window.EGG_MANIFEST = " + json.dumps(man) + ";\n")
print(sum("lab" in m for m in man), "eggs measured")
