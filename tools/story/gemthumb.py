"""Makes tools/story/<NAME>_thumb.jpg with Gemini 3 Pro (image) from the episode's thumb_gen {titles, picks, prompt} (Wikipedia pictures as references).
Never fails the upload: when Gemini gives nothing the upload falls back to the simple layout."""
import base64, io, json, os, subprocess, sys, urllib.request
from pathlib import Path
from PIL import Image

def meta_image(prompt):
    """Meta Muse Image (dev.meta.ai). Returns a PIL image or None; never raises."""
    key = os.environ.get("META_API_KEY")
    if not key:
        return None
    try:
        req = urllib.request.Request("https://api.meta.ai/v1/images/generations",
            data=json.dumps({"model": "muse-image-1.0", "prompt": prompt, "size": "1792x1024", "output_format": "png", "n": 1}).encode(),
            headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
        d = json.load(urllib.request.urlopen(req, timeout=180))["data"][0]
        raw = base64.b64decode(d["b64_json"]) if d.get("b64_json") else urllib.request.urlopen(d["url"], timeout=120).read()
        return Image.open(io.BytesIO(raw)).convert("RGB")
    except Exception as e:
        print("Meta image failed:", repr(e)[:300])
        return None

NAME = os.environ["NAME"]
dst = Path(f"tools/story/{NAME}_thumb.jpg")
if dst.exists():
    sys.exit(0)
g = json.loads(Path(f"tools/story/{NAME}.json").read_text(encoding="utf-8")).get("thumb_gen")
if not g:
    sys.exit(0)
Path("out/thumb").mkdir(parents=True, exist_ok=True)
mim = meta_image(g["prompt"])
if mim:
    mim.resize((1280, 720)).save("out/thumb/meta_muse.jpg", quality=93)
    print("Meta Muse thumbnail made")
env = dict(os.environ, ONLY_GEMINI="1", MODE="make", PICKS="|".join(g.get("picks", [])), PER_PAGE="2" if not g.get("picks") else "4", CF_ACCOUNT_ID="x", CF_API_TOKEN="x")
subprocess.run([sys.executable, "tools/story/thumb_test.py", g["prompt"], ",".join(g.get("titles", []))], env=env)
if mim:   # he chose Meta Muse (2026-12-17); the Gemini picture stays next to it as out/thumb/gemini_*.jpg
    mim.resize((1280, 720)).save(dst, quality=93)
    print("thumbnail made: Meta Muse")
    sys.exit(0)
for f in sorted(Path("out/thumb").glob("gemini_*pro*.jpg")) + sorted(Path("out/thumb").glob("gemini_*.jpg")):
    Image.open(f).convert("RGB").resize((1280, 720)).save(dst, quality=93)
    print("thumbnail made:", f.name); break
else:
    print("no Gemini thumbnail, fallback layout will be used")
