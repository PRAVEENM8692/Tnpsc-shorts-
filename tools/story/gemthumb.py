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
    def small(r):
        im = Image.open(r).convert("RGB"); im.thumbnail((1024, 1024)); bio = io.BytesIO(); im.save(bio, "JPEG", quality=85)
        return "data:image/jpeg;base64," + base64.b64encode(bio.getvalue()).decode()
    imgs = [small(r) for r in list(refs)[:4]]
    tries = []
    rp = "Use the attached real reference photos as the hero of the picture. " + prompt
    for lab, sub in (("all", imgs[:3]), ("first", imgs[:1]), ("second", imgs[1:2]), ("third", imgs[2:3])):   # a content filter can reject one photo, so also try them one by one
        if sub:
            tries.append(("edits:image_url:" + lab, dict(base, prompt=rp, images=[{"image_url": i} for i in sub])))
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


# Every day a different layout (rotated by episode number, never the same one two days running) + always: the real web photos are the hero.
LAYOUTS = [
 "LAYOUT: giant close-up of the hero subject filling the left 60% of the frame, a solid bold-colour block on the right holding the headline stacked in 2-3 huge lines.",
 "LAYOUT: full-bleed hero photo, dark vignette, ONE enormous headline across the middle, a thin bright accent line under it.",
 "LAYOUT: hero photo cut out and placed inside a large circular spotlight on a bright flat-colour background, a thick hand-drawn arrow pointing at it, headline at the top, a big question mark.",
 "LAYOUT: headline stacked huge at the top on a flat colour, hero photo filling the lower two thirds with a red hand-drawn circle and arrow highlighting one detail.",
 "LAYOUT: a giant key number or year (taken from the topic) in enormous outlined digits over a desaturated, darkened hero photo; the headline small and bold underneath.",
 "LAYOUT: newspaper front-page style: torn-paper headline strip, halftone-textured hero photo, a red BREAKING-style tag.",
 "LAYOUT: a collage of 3 overlapping real photos like taped polaroids at slight angles with hand-drawn arrows and scribbles, headline on a bright sticker at the bottom.",
 "LAYOUT: dramatic low-angle hero with strong glow or fire/light behind it, headline on a dark gradient band along the bottom.",
 "LAYOUT: the real map or place photo as the base with a glowing pin, a bright route line and a zoomed circular inset of the hero subject, headline top-left.",
 "LAYOUT: secret-file style: dark desk texture, the real photos pinned with red string, a CLASSIFIED-style stamp, headline on a torn label.",
 "LAYOUT: neon dark style: black background, the hero photo in a glowing neon-outlined frame at the right, headline glowing on the left.",
 "LAYOUT: minimal bright style: solid yellow background, the hero photo cut out large on the right with a soft shadow, bold black headline on the left, one red accent shape.",
]
def full_prompt(prompt, g, name):
    if g.get("layout_fixed"):
        return prompt
    import re
    m = re.search(r"(\d+)", name); num = int(m.group(1)) if m else sum(map(ord, name))
    lay = LAYOUTS[(num * 5) % len(LAYOUTS)]
    return (prompt + " " + lay + " Use the attached REAL reference photos of the actual subject as the hero: cut out and enlarge the main real subject, colour-grade it dramatically, add depth, glow and contrast, never redraw it as a cartoon. "
            "The headline is modern, very bold, high contrast, outlined, perfectly legible on a phone, spelled exactly as given. Do not use a left/right split with a crack.")

NAME = os.environ["NAME"]
dst = Path(f"tools/story/{NAME}_thumb.jpg")
if dst.exists():
    sys.exit(0)
g = json.loads(Path(f"tools/story/{NAME}.json").read_text(encoding="utf-8")).get("thumb_gen")
if not g:
    sys.exit(0)
g = dict(g, prompt=full_prompt(g["prompt"], g, NAME)); print("thumbnail prompt:", g["prompt"])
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
