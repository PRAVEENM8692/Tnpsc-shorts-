"""Test: take ALL the usable pictures (up to PER_PAGE each) of some Wikipedia pages and ask Cloudflare FLUX.2 klein (reference-image mode) for a 16:9 thumbnail picture.
Usage: python tools/story/thumb_test.py "<prompt>" "Page_Title_1,Page_Title_2"  -> out/thumb/ref_*.jpg and out/thumb/thumb_test.jpg"""
import base64, io, json, os, sys, urllib.parse, urllib.request, uuid
from pathlib import Path
from PIL import Image
UA = {"User-Agent": "TNPSCBitesThumbTest/1.0 (https://github.com/PRAVEENM8692/Tnpsc-shorts-)"}
out = Path("out/thumb"); out.mkdir(parents=True, exist_ok=True)
prompt, titles = sys.argv[1], [t.strip() for t in sys.argv[2].split(",") if t.strip()]
refs = []
API = "https://en.wikipedia.org/w/api.php?"
def api(**q):
    q["format"] = "json"
    return json.load(urllib.request.urlopen(urllib.request.Request(API + urllib.parse.urlencode(q), headers=UA), timeout=60))
PER_PAGE = int(os.environ.get("PER_PAGE", "4"))   # every usable picture on each page, up to this many per page
for t in titles:
    try:
        files = [f for f in api(action="parse", page=t, prop="images", redirects=1)["parse"]["images"] if f.lower().endswith((".jpg", ".jpeg", ".png"))]
        got = 0
        for f in files:
            if got >= PER_PAGE:
                break
            info = next(iter(api(action="query", titles="File:" + f, prop="imageinfo", iiprop="url|size", iiurlwidth=1024)["query"]["pages"].values()))["imageinfo"][0]
            if info.get("width", 0) < 300 or info.get("height", 0) < 300:
                continue   # icons, flags, logos
            raw = urllib.request.urlopen(urllib.request.Request(info.get("thumburl") or info["url"], headers=UA), timeout=120).read()
            im = Image.open(io.BytesIO(raw)).convert("RGB"); im.thumbnail((1024, 1024))
            p = out / f"ref_{len(refs)}.jpg"; im.save(p, quality=92); refs.append(p); got += 1; print("ref", t, f, im.size)
    except Exception as e:
        print("page failed", t, e)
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
    print("OK thumb_test.jpg")
except urllib.error.HTTPError as e:
    print("FAILED", e.code, e.read()[:400])
