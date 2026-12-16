"""Test: take the lead picture of some Wikipedia pages and ask Cloudflare FLUX.2 klein (reference-image mode) for a 16:9 thumbnail picture.
Usage: python tools/story/thumb_test.py "<prompt>" "Page_Title_1,Page_Title_2"  -> out/thumb/ref_*.jpg and out/thumb/thumb_test.jpg"""
import base64, io, json, os, sys, urllib.parse, urllib.request, uuid
from pathlib import Path
from PIL import Image
UA = {"User-Agent": "TNPSCBitesThumbTest/1.0 (https://github.com/PRAVEENM8692/Tnpsc-shorts-)"}
out = Path("out/thumb"); out.mkdir(parents=True, exist_ok=True)
prompt, titles = sys.argv[1], [t.strip() for t in sys.argv[2].split(",") if t.strip()]
refs = []
for i, t in enumerate(titles):
    try:
        j = json.load(urllib.request.urlopen(urllib.request.Request("https://en.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(t), headers=UA), timeout=60))
        src = (j.get("originalimage") or j.get("thumbnail") or {}).get("source")
        raw = urllib.request.urlopen(urllib.request.Request(src, headers=UA), timeout=120).read()
        im = Image.open(io.BytesIO(raw)).convert("RGB"); im.thumbnail((1024, 1024))
        p = out / f"ref_{i}.jpg"; im.save(p, quality=92); refs.append(p); print("ref", t, src, im.size)
    except Exception as e:
        print("ref failed", t, e)
url = f"https://api.cloudflare.com/client/v4/accounts/{os.environ['CF_ACCOUNT_ID']}/ai/run/@cf/black-forest-labs/flux-2-klein-4b"
b = uuid.uuid4().hex
body = b""
for k, v in (("prompt", prompt[:2000]), ("width", "1280"), ("height", "720")):
    body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
for i, p in enumerate(refs[:4]):
    body += (f'--{b}\r\nContent-Disposition: form-data; name="input_image_{i}"; filename="r{i}.jpg"\r\nContent-Type: image/jpeg\r\n\r\n').encode() + p.read_bytes() + b"\r\n"
body += f"--{b}--\r\n".encode()
req = urllib.request.Request(url, body, {"Authorization": "Bearer " + os.environ["CF_API_TOKEN"], "Content-Type": f"multipart/form-data; boundary={b}"})
try:
    r = json.load(urllib.request.urlopen(req, timeout=240))
    Image.open(io.BytesIO(base64.b64decode(r["result"]["image"]))).convert("RGB").save(out / "thumb_test.jpg", quality=92)
    print("OK thumb_test.jpg")
except urllib.error.HTTPError as e:
    print("FAILED", e.code, e.read()[:400])
