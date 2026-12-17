"""Test: take ALL the usable pictures (up to PER_PAGE each) of some Wikipedia pages and ask Cloudflare FLUX.2 klein (reference-image mode) for a 16:9 thumbnail picture.
Usage: python tools/story/thumb_test.py "<prompt>" "Page_Title_1,Page_Title_2"  -> out/thumb/ref_*.jpg and out/thumb/thumb_test.jpg"""
import base64, io, json, os, sys, urllib.parse, urllib.request, uuid
from pathlib import Path
from PIL import Image
UA = {"User-Agent": "TNPSCBitesThumbTest/1.0 (https://github.com/PRAVEENM8692/Tnpsc-shorts-)"}
out = Path("out/thumb"); out.mkdir(parents=True, exist_ok=True)
prompt, titles = sys.argv[1], [t.strip() for t in sys.argv[2].split(",") if t.strip()]
MODE = os.environ.get("MODE", "make")                      # fetch = only download every usable picture + a numbered contact sheet; make = draw the thumbnail
PICKS = [x.strip() for x in os.environ.get("PICKS", "").split("|") if x.strip()]   # Wikimedia file names chosen after looking at the fetch result
refs = []
per_page_refs = {}
names = []
API = "https://en.wikipedia.org/w/api.php?"
def api(**q):
    q["format"] = "json"
    return json.load(urllib.request.urlopen(urllib.request.Request(API + urllib.parse.urlencode(q), headers=UA), timeout=60))
PER_PAGE = int(os.environ.get("PER_PAGE", "4" if MODE == "make" else "12"))   # every usable picture on each page, up to this many per page
for t in titles:
    try:
        files = [f for f in api(action="parse", page=t, prop="images", redirects=1)["parse"]["images"] if f.lower().endswith((".jpg", ".jpeg", ".png"))]
        got = 0
        for f in files:
            if PICKS and f.replace(" ", "_") not in [x.replace(" ", "_") for x in PICKS]:
                continue
            if got >= PER_PAGE:
                break
            info = next(iter(api(action="query", titles="File:" + f, prop="imageinfo", iiprop="url|size", iiurlwidth=1024)["query"]["pages"].values()))["imageinfo"][0]
            if info.get("width", 0) < 300 or info.get("height", 0) < 300:
                continue   # icons, flags, logos
            raw = urllib.request.urlopen(urllib.request.Request(info.get("thumburl") or info["url"], headers=UA), timeout=120).read()
            im = Image.open(io.BytesIO(raw)).convert("RGB"); im.thumbnail((1024, 1024))
            p = out / f"ref_{t}_{got}.jpg"; im.save(p, quality=92); per_page_refs.setdefault(t, []).append(p); got += 1; names.append((p.name, t, f)); print("ref", p.name, t, f, im.size)
    except Exception as e:
        print("page failed", t, e)

refs = [lst[k] for k in range(PER_PAGE) for lst in per_page_refs.values() if k < len(lst)]   # interleave: first picture of every person, then the second ...
refs = sorted(out.glob("ref_web_*.jpg")) + refs   # pictures from any website come first
if MODE == "fetch":
    from PIL import ImageDraw
    json.dump(names, open(out / "refs.json", "w"), ensure_ascii=False, indent=1)
    cols = 4; rows = (len(names) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 320, max(rows, 1) * 340), "white")
    for i, (fn, t, f) in enumerate(names):
        im = Image.open(out / fn); im.thumbnail((300, 300)); sheet.paste(im, ((i % cols) * 320 + 10, (i // cols) * 340 + 10))
        ImageDraw.Draw(sheet).text(((i % cols) * 320 + 10, (i // cols) * 340 + 312), f"{i+1}. {f[:40]}", fill="black")
    sheet.save(out / "contact_sheet.jpg", quality=88); print("OK fetch", len(names), "pictures"); sys.exit(0)
# --- Hugging Face Spaces (free, via the HF_TOKEN secret): several candidate editors, each given ALL the reference pictures ---
def data_url_to_jpg(val, dst):
    if isinstance(val, str):
        try: val = json.loads(val)
        except Exception: pass
    img = val.get("image") if isinstance(val, dict) else val
    Image.open(io.BytesIO(base64.b64decode(str(img).split(",", 1)[-1]))).convert("RGB").save(dst, quality=92)
if os.environ.get("HF_TOKEN") and refs and not os.environ.get("ONLY_GEMINI"):
    from gradio_client import Client
    b64 = json.dumps([base64.b64encode(p.read_bytes()).decode() for p in refs[:3]])
    for sp, kw, name in (
        ("akhaliq/Qwen-Image-Edit-2511-LoRAs-Fast", dict(images_b64_json=b64, prompt=prompt, randomize_seed=True, seed=0, steps=8, guidance_scale=1.0), "hf_qwen2511.jpg"),
        ("prithivMLmods/Flux.2-Klein-Edit-Ultra-Fast", dict(images_b64_json=b64, prompt=prompt, randomize_seed=True, seed=0, width=1280, height=720, steps=4, guidance_scale=1.0), "hf_flux2klein.jpg"),
    ):
        try:
            res = Client(sp, token=os.environ["HF_TOKEN"]).predict(api_name="/edit_image", **kw)
            data_url_to_jpg(res, out / name); print("OK", sp, name)
        except Exception as e:
            print("FAILED", sp, str(e)[:300])
# --- Cloudflare-hosted OpenAI GPT Image (several model ids / body shapes tried; every answer is logged) ---
def gpt_image():
    imgs = [base64.b64encode(p.read_bytes()).decode() for p in refs[:4]]
    for mid in ("openai/gpt-image-2", "openai/gpt-image-1.5"):
        for inp in ({"prompt": prompt, "images": ["data:image/jpeg;base64," + i for i in imgs]}, {"prompt": prompt, "images": ["data:image/jpeg;base64," + i for i in imgs], "size": "1536x1024", "quality": "high"}):
            try:
                rq = urllib.request.Request(f"https://api.cloudflare.com/client/v4/accounts/{os.environ['CF_ACCOUNT_ID']}/ai/run", json.dumps({"model": mid, "input": inp}).encode(), {"Authorization": "Bearer " + os.environ["CF_API_TOKEN"], "Content-Type": "application/json"})
                raw = urllib.request.urlopen(rq, timeout=280).read()
                print("RAW", mid, raw[:300])
                r = json.loads(raw); res = r.get("result", r)
                v = res.get("image") or (res.get("data") or [{}])[0].get("b64_json") or (res.get("images") or [None])[0]
                if isinstance(v, dict): v = v.get("b64_json") or v.get("image")
                Image.open(io.BytesIO(base64.b64decode(str(v).split(",", 1)[-1]))).convert("RGB").save(out / "cf_gptimage.jpg", quality=92)
                print("OK", mid, "cf_gptimage.jpg"); return
            except Exception as e:
                print("FAILED", mid, str(e)[:200], (e.read()[:500] if hasattr(e, "read") else ""))
try: gpt_image()
except Exception as e: print("FAILED gpt_image", str(e)[:200])
# --- Google Gemini image models (Nano Banana family) with ALL reference pictures, GEMINI_API_KEY secret ---
def gemini_image():
    key = os.environ.get("GEMINI_API_KEY")
    if not key: print("NO GEMINI_API_KEY"); return
    parts = [{"text": prompt}] + [{"inline_data": {"mime_type": "image/jpeg", "data": base64.b64encode(p.read_bytes()).decode()}} for p in refs[:4]]
    for mid in (("gemini-3-pro-image-preview", "gemini-3.1-flash-image-preview") if os.environ.get("ONLY_GEMINI") else ("gemini-3-pro-image-preview", "gemini-2.5-flash-image", "gemini-3.1-flash-image-preview")):
        if os.environ.get("ONLY_GEMINI") and list(out.glob("gemini_*.jpg")): break
        try:
            rq = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{mid}:generateContent?key={key}", json.dumps({"contents": [{"parts": parts}], "generationConfig": {"responseModalities": ["IMAGE", "TEXT"], "imageConfig": {"aspectRatio": "16:9"}}}).encode(), {"Content-Type": "application/json"})
            r = json.load(urllib.request.urlopen(rq, timeout=240))
            cand = (r.get("candidates") or [{}])[0]
            ps = (cand.get("content") or {}).get("parts") or []
            img = next((q["inlineData"]["data"] for q in ps if "inlineData" in q), None)
            print("INFO", mid, cand.get("finishReason"), [q.get("text", "")[:150] for q in ps if "text" in q], str(r.get("promptFeedback", ""))[:200])
            if img:
                Image.open(io.BytesIO(base64.b64decode(img))).convert("RGB").save(out / f"gemini_{mid}.jpg", quality=92); print("OK", mid)
        except Exception as e:
            print("FAILED", mid, str(e)[:150], (e.read()[:400] if hasattr(e, "read") else ""))
try: gemini_image()
except Exception as e: print("FAILED gemini", str(e)[:200])
if os.environ.get("ONLY_GEMINI"): sys.exit(0)
url = f"https://api.cloudflare.com/client/v4/accounts/{os.environ['CF_ACCOUNT_ID']}/ai/run/@cf/black-forest-labs/flux-2-klein-4b"
b = uuid.uuid4().hex
body = b""
for k, v in (("prompt", prompt[:2000]), ("width", "1280"), ("height", "720")):
    body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
for i, p in enumerate(refs[:int(os.environ.get('MAX_REFS','4'))]):
    body += (f'--{b}\r\nContent-Disposition: form-data; name="input_image_{i}"; filename="r{i}.jpg"\r\nContent-Type: image/jpeg\r\n\r\n').encode() + p.read_bytes() + b"\r\n"
body += f"--{b}--\r\n".encode()
req = urllib.request.Request(url, body, {"Authorization": "Bearer " + os.environ["CF_API_TOKEN"], "Content-Type": f"multipart/form-data; boundary={b}"})
try:
    r = json.load(urllib.request.urlopen(req, timeout=240))
    Image.open(io.BytesIO(base64.b64decode(r["result"]["image"]))).convert("RGB").save(out / "thumb_test.jpg", quality=92)
    print("OK cf thumb_test.jpg")
except Exception as e:
    print("FAILED cloudflare", str(e)[:200], (e.read()[:300] if hasattr(e, "read") else ""))
