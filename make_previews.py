# Makes JPEG previews of every .tif in the parent folder + manifest.js for the scorer.
# Re-run any time: skips previews that already exist and adds new / newly-synced files.
import glob, os, json, sys, time
from multiprocessing import Pool
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
OUT = os.path.join(HERE, "previews")
os.makedirs(OUT, exist_ok=True)
def one(f):
    n = os.path.basename(f)
    dst = os.path.join(OUT, n[:-4] + ".jpg")
    if os.path.exists(dst): return (n, True)
    if os.path.getsize(f) == 0: return (n, False)
    try:
        im = Image.open(f).convert("RGB").reduce(3)   # 2448x2048 -> 816x683
        im.save(dst + ".tmp", "JPEG", quality=85); os.replace(dst + ".tmp", dst)
        return (n, True)
    except Exception:
        return (n, False)
if __name__ == "__main__":
    limit = float(sys.argv[1]) if len(sys.argv) > 1 else 1e9
    t0 = time.time()
    fs = sorted(glob.glob(os.path.join(SRC, "*.tif")))
    res = {}
    p = Pool(4)
    for n, ok in p.imap_unordered(one, fs):
        res[n] = ok
        if time.time() - t0 > limit: break
    p.terminate()
    for f in fs:
        n = os.path.basename(f)
        if n not in res: res[n] = os.path.exists(os.path.join(OUT, n[:-4] + ".jpg"))
    man = [{"f": n, "ok": res[n]} for n in sorted(res)]
    with open(os.path.join(HERE, "manifest.js"), "w") as fh:
        fh.write("window.EGG_MANIFEST = " + json.dumps(man) + ";\n")
    k = sum(res.values()); print(f"{k} previews ready, {len(res)-k} missing")
