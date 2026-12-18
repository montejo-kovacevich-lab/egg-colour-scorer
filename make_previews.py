# Makes JPEG previews of every photo (.tif/.tiff/.jpg/.jpeg/.png, any case) in the parent folder
# + manifest.js for the scorer, then measures egg colours. Photo names can be anything.
# Re-run any time: skips previews that already exist and adds new / newly-synced files.
import glob, os, json, subprocess, sys, time
from multiprocessing import Pool
from PIL import Image
EXTS = (".tif", ".tiff", ".jpg", ".jpeg", ".png")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
OUT = os.path.join(HERE, "previews")
os.makedirs(OUT, exist_ok=True)
def one(f):
    n = os.path.basename(f)
    dst = os.path.join(OUT, os.path.splitext(n)[0] + ".jpg")
    if os.path.exists(dst): return (n, True)
    if os.path.getsize(f) == 0: return (n, False)
    try:
        im = Image.open(f).convert("RGB"); im.thumbnail((900, 900))   # e.g. 2448x2048 -> 900x753
        im.save(dst + ".tmp", "JPEG", quality=85); os.replace(dst + ".tmp", dst)
        return (n, True)
    except Exception:
        return (n, False)
if __name__ == "__main__":
    limit = float(sys.argv[1]) if len(sys.argv) > 1 else 1e9
    t0 = time.time()
    fs = sorted(f for f in glob.glob(os.path.join(SRC, "*")) if f.lower().endswith(EXTS) and os.path.isfile(f))
    stems = {}
    for f in fs: stems.setdefault(os.path.splitext(os.path.basename(f))[0], []).append(os.path.basename(f))
    for s, ns in stems.items():
        if len(ns) > 1: print("warning: same name, different extension (only one preview kept):", ", ".join(ns))
    res = {}
    p = Pool(4)
    for n, ok in p.imap_unordered(one, fs):
        res[n] = ok
        if time.time() - t0 > limit: break
    p.terminate()
    for f in fs:
        n = os.path.basename(f)
        if n not in res: res[n] = os.path.exists(os.path.join(OUT, os.path.splitext(n)[0] + ".jpg"))
    man = [{"f": n, "ok": res[n]} for n in sorted(res)]
    with open(os.path.join(HERE, "manifest.js"), "w") as fh:
        fh.write("window.EGG_MANIFEST = " + json.dumps(man) + ";\n")
    k = sum(res.values()); print(f"{k} previews ready, {len(res)-k} missing")
    # measure egg colours (for the reference eggs) in the same go
    subprocess.run([sys.executable, os.path.join(HERE, "egg_colour_features.py")], check=True)
