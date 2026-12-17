"""Makes tools/story/<NAME>_thumb.jpg with Gemini 3 Pro (image) from the episode's thumb_gen {titles, picks, prompt} (Wikipedia pictures as references).
Never fails the upload: when Gemini gives nothing the upload falls back to the simple layout."""
import base64, io, json, os, subprocess, sys, urllib.request
from pathlib import Path
from PIL import Image

def meta_image(prompt, refs=()):
    """Meta Muse Image (dev.meta.ai) with the Wikipedia reference pictures when it accepts them, else prompt only. Returns a PIL image or None; never raises."""
    key = os.environ.get("META_API_KEY")
    if not key:
        return None
    base = {"model": "muse-image-1.0", "size": "1792x1024", "output_format": "png", "n": 1}
    imgs = ["data:image/jpeg;base64," + base64.b64encode(Path(r).read_bytes()).decode() for r in list(refs)[:4]]
    tries = []
    if imgs:
        rp = "Use the attached reference pictures as the real look of the subjects. " + prompt
        raw64 = [i.split(",", 1)[1] for i in imgs]
        for lab, shape in (("image_url", [{"image_url": i} for i in imgs]), ("url", [{"url": i} for i in imgs]), ("b64_json", [{"b64_json": r} for r in raw64]), ("data", [{"type": "base64", "media_type": "image/jpeg", "data": r} for r in raw64]), ("image", [{"image": i} for i in imgs])):
            tries.append(("edits:" + lab, dict(base, prompt=rp, images=shape)))
    tries.append(("generations", dict(base, prompt=prompt)))
    for label, body in tries:
        url = "https://api.meta.ai/v1/images/" + ("edits" if label.startswith("edits") else "generations")
        try:
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
            d = json.load(urllib.request.urlopen(req, timeout=240))["data"][0]
            raw = base64.b64decode(d["b64_json"]) if d.get("b64_json") else urllib.request.urlopen(d["url"], timeout=120).read()
            print("Meta image OK via", label, "(with references)" if "images" in body or "image_urls" in body else "(prompt only)")
            return Image.open(io.BytesIO(raw)).convert("RGB")
        except Exception as e:
            import re as _re
            print("Meta", label, "failed:", repr(e)[:100], _re.sub(r"[A-Za-z0-9+/=]{200,}", "B64", (e.read()[:20000].decode("utf-8", "ignore") if hasattr(e, "read") else ""))[:500])
    return None


NAME = os.environ["NAME"]
dst = Path(f"tools/story/{NAME}_thumb.jpg")
if dst.exists():
    sys.exit(0)
g = json.loads(Path(f"tools/story/{NAME}.json").read_text(encoding="utf-8")).get("thumb_gen")
if not g:
    sys.exit(0)
Path("out/thumb").mkdir(parents=True, exist_ok=True)
subprocess.run([sys.executable, "tools/story/refs_web.py"], env=dict(os.environ))   # pictures from any websites (never fails)
env = dict(os.environ, ONLY_GEMINI="1", MODE="make", PICKS="|".join(g.get("picks", [])), PER_PAGE="2" if not g.get("picks") else "4", CF_ACCOUNT_ID="x", CF_API_TOKEN="x")
subprocess.run([sys.executable, "tools/story/thumb_test.py", g["prompt"], ",".join(g.get("titles", []))], env=env)
mim = meta_image(g["prompt"], sorted(Path("out/thumb").glob("ref_*.jpg"), key=lambda p: (not p.name.startswith("ref_web"), p.name)))
if mim:   # he chose Meta Muse (2026-12-17); the Gemini picture stays next to it as out/thumb/gemini_*.jpg
    mim.resize((1280, 720)).save("out/thumb/meta_muse.jpg", quality=93)
    mim.resize((1280, 720)).save(dst, quality=93)
    print("thumbnail made: Meta Muse")
    sys.exit(0)
for f in sorted(Path("out/thumb").glob("gemini_*pro*.jpg")) + sorted(Path("out/thumb").glob("gemini_*.jpg")):
    Image.open(f).convert("RGB").resize((1280, 720)).save(dst, quality=93)
    print("thumbnail made:", f.name); break
else:
    print("no Gemini thumbnail, fallback layout will be used")
