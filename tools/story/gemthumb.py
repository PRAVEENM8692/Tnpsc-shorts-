"""Makes tools/story/<NAME>_thumb.jpg with Gemini 3 Pro (image) from the episode's thumb_gen {titles, picks, prompt} (Wikipedia pictures as references).
Never fails the upload: when Gemini gives nothing the upload falls back to the simple layout."""
import json, os, subprocess, sys
from pathlib import Path
from PIL import Image
NAME = os.environ["NAME"]
dst = Path(f"tools/story/{NAME}_thumb.jpg")
if dst.exists():
    sys.exit(0)
g = json.loads(Path(f"tools/story/{NAME}.json").read_text(encoding="utf-8")).get("thumb_gen")
if not g:
    sys.exit(0)
env = dict(os.environ, ONLY_GEMINI="1", MODE="make", PICKS="|".join(g.get("picks", [])), PER_PAGE="2" if not g.get("picks") else "4", CF_ACCOUNT_ID="x", CF_API_TOKEN="x")
subprocess.run([sys.executable, "tools/story/thumb_test.py", g["prompt"], ",".join(g.get("titles", []))], env=env)
for f in sorted(Path("out/thumb").glob("gemini_*pro*.jpg")) + sorted(Path("out/thumb").glob("gemini_*.jpg")):
    Image.open(f).convert("RGB").resize((1280, 720)).save(dst, quality=93)
    print("thumbnail made:", f.name); break
else:
    print("no Gemini thumbnail, fallback layout will be used")
