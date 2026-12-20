#!/usr/bin/env python3
"""Paper-collage explainer video tool. One CLI so each step is one quiet tool call.
  cv.py init <name>                       make ~/collage/<name>, copy the engine, check the sandbox
  cv.py timings <voice.wav> [--script f]  phrase timings from pauses (+ align the script text to them)
  cv.py timings --script f                no voice: estimate timings from the text
  cv.py transcribe                        fallback only: speech-to-text when the user has no script (slow)
  cv.py check                             build errors + lint (cropped/overlapping/tiny text, lines with nothing new)
  cv.py sheet auto | t1 t2 ...            3x3 contact sheets to look at (one image = nine frames)
  cv.py review                            one review pass (3 needed): every frame at 24 fps + sync + numbers, makes the pass sheet
  cv.py rate <0-10> "<note>"              your rating of the pass you just looked at
  cv.py go [--no-music]                   render -> sound -> final mp4 (only after 3 rated passes; resumable)
  cv.py font <fontsource-package>         add a font for a script other than Tamil/Latin
Project is found from the current directory, or pass --p <name>."""
import sys, os, json, re, glob, shutil, subprocess, asyncio, time, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); SKILL = os.path.dirname(HERE); ENG = os.path.join(SKILL, "engine")
ROOT = os.path.expanduser("~/collage"); FPS = 30

def say(*a): print(*a, flush=True)
def die(m): say("ERROR:", m); sys.exit(1)
def sh(cmd, **k):
    try: return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, **k)
    except subprocess.TimeoutExpired: return subprocess.CompletedProcess(cmd, 124, "timed out", "")

def proj(argv):
    if "--p" in argv:
        i = argv.index("--p"); n = argv[i + 1]; del argv[i:i + 2]; d = os.path.join(ROOT, n)
    else:
        d = os.getcwd()
        if not os.path.exists(os.path.join(d, "project.json")):
            c = sorted(glob.glob(os.path.join(ROOT, "*", "project.json")), key=os.path.getmtime)
            if not c: die("no project yet - run: cv.py init <name>")
            d = os.path.dirname(c[-1])
    if not os.path.exists(os.path.join(d, "project.json")): die("no project at " + d)
    return d
def pj(d, **upd):
    f = os.path.join(d, "project.json"); j = json.load(open(f))
    if upd: j.update(upd); json.dump(j, open(f, "w"), ensure_ascii=False, indent=1)
    return j

# ------------------------------------------------------------------ sandbox
_FF = None
def FF():
    """ffmpeg from the system, else the one bundled in the imageio-ffmpeg pip package"""
    global _FF
    if _FF: return _FF
    p = None if os.environ.get("COLLAGE_NO_SYSTEM_FFMPEG") else shutil.which("ffmpeg")
    if not p:
        try: import imageio_ffmpeg
        except Exception:
            sh([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "imageio-ffmpeg"]); sh([sys.executable, "-m", "pip", "install", "-q", "imageio-ffmpeg"])
        try:
            import importlib, imageio_ffmpeg; importlib.reload(imageio_ffmpeg); p = imageio_ffmpeg.get_ffmpeg_exe()
        except Exception: p = None
    if not p: die("ffmpeg is missing and could not be installed - the video cannot be encoded in this sandbox.")
    _FF = p; return p
_BR = None
def browser():
    """(path, fallback?) - system Chrome if there is one, else a Chromium that installs through npm only."""
    global _BR
    if _BR: return _BR
    if not os.environ.get("COLLAGE_NO_SYSTEM_CHROME"):
        for c in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
            p = shutil.which(c)
            if p: _BR = (p, False); return _BR
    d = os.path.expanduser("~/.cache/collage-chromium"); os.makedirs(d, exist_ok=True)
    if shutil.which("npm") and shutil.which("node"):
        if not os.path.exists(os.path.join(d, "node_modules", "@sparticuz", "chromium")): sh(["npm", "i", "--silent", "--prefix", d, "@sparticuz/chromium"])
        r = sh(["node", "-e", "import('@sparticuz/chromium').then(async m=>{const c=m.default||m;console.log('PATH='+await c.executablePath())}).catch(e=>console.log('ERR'))"], cwd=d)
        m = re.search(r"PATH=(\S+)", r.stdout)
        if m and os.path.exists(m.group(1)): _BR = (m.group(1), True); return _BR
    _BR = (None, False); return _BR
def ensure():
    miss = []
    for mod, pipn in (("numpy", "numpy"), ("cv2", "opencv-python-headless"), ("scipy", "scipy"), ("soundfile", "soundfile"), ("playwright", "playwright")):
        try: __import__(mod)
        except Exception: miss.append(pipn)
    if miss:
        r = sh([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages"] + miss)
        if r.returncode: r = sh([sys.executable, "-m", "pip", "install", "-q"] + miss)
        if r.returncode: die("pip could not install " + " ".join(miss) + "\n" + r.stdout[-400:])
    FF()
    b, fb = browser()
    if not b:
        r = sh([sys.executable, "-m", "playwright", "install", "chromium"])
        if r.returncode: die("No Chrome/Chromium in this sandbox and none could be installed. Tell the user this environment cannot film the page; do not try another renderer.")
    return (b + (" (npm fallback)" if fb else "")) if b else None

async def open_page(pw, d, html="film.html", scale=1, vw=1920, vh=1080):
    b, fb = browser(); kw = {"args": ["--no-sandbox", "--force-color-profile=srgb", "--disable-lcd-text"] + (["--no-zygote", "--disable-gpu", "--font-render-hinting=none"] if fb else [])}
    if b: kw["executable_path"] = b
    br = await pw.chromium.launch(**kw)
    pg = await br.new_page(viewport={"width": vw, "height": vh}, device_scale_factor=scale)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.goto("file://" + os.path.abspath(os.path.join(d, html)))   # absolute: a relative work dir gave ERR_INVALID_URL (20 Dec)
    return br, pg, errs
async def open_film(pw, d, scale=1):
    br, pg, errs = await open_page(pw, d, scale=scale)
    try: await pg.wait_for_function("window.READY===true", timeout=40000)
    except Exception: await br.close(); die("page did not start: " + "; ".join(errs[:3]))
    be = await pg.evaluate("window.BUILD_ERROR||''")
    if be or errs: await br.close(); die("scenes.js: " + (be or errs[0]))
    meta = await pg.evaluate("window.META"); json.dump(meta, open(os.path.join(d, "meta.json"), "w"))
    meta["_warn"] = await pg.evaluate("window.WARN||[]")
    return br, pg, meta

# ------------------------------------------------------------------ init
SKELETON = """// scenes.js - the film. One S.<template>() per idea; times come from L(i) / L(i,'word'). See SKILL.md.
FILM({finalHit: 0,
 scenes: [
 ]
});
"""
def cmd_init(argv):
    if not argv: die("usage: cv.py init <name>")
    name = re.sub(r"[^A-Za-z0-9_-]+", "-", argv[0]).strip("-") or "film"; d = os.path.join(ROOT, name)
    os.makedirs(os.path.join(d, "assets"), exist_ok=True); os.makedirs(os.path.join(d, "out"), exist_ok=True)
    for f in ("film.html", "engine.js", "assets.html", "assets_lib.js", "map_land.js", "templates.js", "motion.js"): shutil.copy(os.path.join(ENG, f), os.path.join(d, f))
    if not os.path.exists(os.path.join(d, "timings.js")): open(os.path.join(d, "timings.js"), "w").write("window.TIMINGS={dur:0,lines:[]};")
    if not os.path.exists(os.path.join(d, "fonts")): shutil.copytree(os.path.join(ENG, "fonts"), os.path.join(d, "fonts"))
    for f, body in (("my_assets.js", "// this film's own pictures: PERSON('name', {pose, face, hat, body, hold})  or  A('name', w, h, `<svg markup>`)  (see references/assets.md)\n"), ("scenes.js", SKELETON)):
        if not os.path.exists(os.path.join(d, f)): open(os.path.join(d, f), "w").write(body)
    if not os.path.exists(os.path.join(d, "project.json")): json.dump({"name": name}, open(os.path.join(d, "project.json"), "w"))
    b = ensure()
    say(f"project {d}\nbrowser {b or 'playwright chromium'} | ffmpeg {FF()}\nwrite: {d}/scenes.js")

# ------------------------------------------------------------------ timings
def save_timings(d, T):
    json.dump(T, open(os.path.join(d, "timings.json"), "w"), ensure_ascii=False)
    open(os.path.join(d, "timings.js"), "w", encoding="utf-8").write("window.TIMINGS=" + json.dumps({"dur": T["dur"], "lines": [[a, b, x] for a, b, x in T["lines"]]}, ensure_ascii=False) + ";")
def clauses(txt):
    return [c.strip() for c in re.split(r"(?<=[.?!…,;:\n])\s*", txt.replace("\r", "")) if c.strip(" .?!…,;:\n")]
def nchar(s): return max(1, len(re.sub(r"\s", "", s)))
def weight(ch):
    import unicodedata
    k = unicodedata.category(ch)
    if k[0] == "N": return 2.5                          # a digit takes long to say
    if k[0] != "L": return 0.0                          # spaces, marks, punctuation
    return 0.4 if ch.isascii() else 1.0
def align(txt, segs):
    """Give each pause-separated segment its share of the script. Each segment should hold about (its duration x the
    overall speaking rate) of text, and pauses prefer to fall on punctuation: solved exactly with a small DP."""
    txt = re.sub(r"\s+", " ", txt.strip()); cum = [0.0]
    for ch in txt: cum.append(cum[-1] + weight(ch))
    total = cum[-1] or 1.0; sp = sum(e - s for s, e in segs); rate = total / sp
    gaps = [0] + [i for i, ch in enumerate(txt) if ch == " "] + [len(txt)]; G = len(gaps); m = len(segs)
    if G - 1 < m: return [(s, e, "") for s, e in segs]
    pen = [0.0 if (g == 0 or g == len(txt) or txt[g - 1] in ".?!…,;:") else 7.0 for g in gaps]
    INF = 1e18; D = [[INF] * G for _ in range(m + 1)]; B = [[0] * G for _ in range(m + 1)]; D[0][0] = 0.0; el = 0.0
    for j in range(1, m + 1):
        want = (segs[j - 1][1] - segs[j - 1][0]) * rate; el += segs[j - 1][1] - segs[j - 1][0]; mid = el * rate
        for g in range(j, G - (m - j)):
            if j == m and g != G - 1: continue
            if j < m and abs(cum[gaps[g]] - mid) > 45: continue          # stay near the constant-rate position
            best = INF; bk = 0
            for k in range(j - 1, g):
                if D[j - 1][k] >= INF: continue
                c = D[j - 1][k] + abs((cum[gaps[g]] - cum[gaps[k]]) - want)
                if c < best: best = c; bk = k
            D[j][g] = best + (pen[g] if j < m else 0); B[j][g] = bk
    if D[m][G - 1] >= INF: return [(s, e, "") for s, e in segs]
    cuts = [G - 1]
    for j in range(m, 0, -1): cuts.append(B[j][cuts[-1]])
    cuts = cuts[::-1]
    return [(s, e, txt[gaps[cuts[i]]:gaps[cuts[i + 1]]].strip()) for i, (s, e) in enumerate(segs)]
def silences(wav):
    r = sh([FF(), "-hide_banner", "-i", wav, "-af", "silencedetect=noise=-38dB:d=0.22", "-f", "null", "-"])
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stdout)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stdout)]
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r.stdout)
    if not m: die("could not read the audio file")
    dur = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
    segs = []; t = 0.0
    for i, s in enumerate(st):
        if s - t > 0.15: segs.append((round(t, 2), round(s, 2)))
        t = en[i] if i < len(en) else dur
    if dur - t > 0.15: segs.append((round(t, 2), round(dur, 2)))
    return segs, dur
def cmd_timings(argv):
    d = proj(argv); script = None
    if "--script" in argv:
        i = argv.index("--script"); script = open(argv[i + 1], encoding="utf-8").read(); del argv[i:i + 2]
    wav = argv[0] if argv else None
    if wav:
        dst = os.path.join(d, "voice" + os.path.splitext(wav)[1].lower()); shutil.copy(wav, dst)
        segs, dur = silences(dst); rows = [(s, e, "") for s, e in segs]
        if script: rows = align(script, segs)
        pj(d, voice=dst)
    else:
        if not script: die("give a voice file, or --script text.txt")
        t = 0.3; rows = []
        for c in clauses(script):
            du = max(1.0, nchar(c) / 15.0); rows.append((round(t, 2), round(t + du, 2), c)); t += du + 0.35
        dur = t + 0.4; pj(d, voice=None)
    save_timings(d, {"dur": dur, "lines": rows})
    say(f"dur {dur:.2f}  (film dur = {dur + 0.35:.2f}, available in scenes.js as DUR)")
    for i, (s, e, x) in enumerate(rows): say(f"{i:2d} {s:6.2f}-{e:6.2f} {x}")
    say("in scenes.js use L(i) for the start of line i, L(i,'word') for the moment a word is spoken, LE(i) for its end. The voice array is filled in automatically.")
    if wav and script: say("text per line is an estimate from speaking rate: sanity-check it (a 0.3s line is one short word) and shift words between neighbours if needed.")
    if wav and not script: say("no script given: ask the user to paste the exact script (best), or run cv.py transcribe (slow, needs a model download).")

ASR_MIRROR = os.environ.get("COLLAGE_ASR_REPO", "https://github.com/stickman-updates-tamil/collage-asr-medium")   # int8 whisper-medium split in <100 MB parts
ASR_RELEASE = "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-medium.tar.bz2"
def asr_model(budget=150):
    """Returns the model folder, or None after printing what to do. Resumable: each call works for at most `budget` s."""
    md = os.path.expanduser("~/.cache/collage-asr"); os.makedirs(md, exist_ok=True); t0 = time.time()
    done = lambda: all(os.path.exists(os.path.join(md, f)) for f in ("medium-encoder.int8.onnx", "medium-decoder.int8.onnx", "medium-tokens.txt"))
    if done(): return md
    if not shutil.which("git"): sh(["bash", "-c", "apt-get install -y -q git >/dev/null 2>&1 || true"])
    rp = os.path.join(md, "repo")
    if shutil.which("git"):                                    # github.com only (allowed on every plan); per-file, so it resumes
        if not os.path.exists(os.path.join(rp, ".git")):
            r = sh(["git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--no-checkout", ASR_MIRROR, rp], timeout=60)
            if r.returncode: shutil.rmtree(rp, ignore_errors=True)
        if os.path.exists(os.path.join(rp, ".git")):
            files = sh(["git", "-C", rp, "ls-tree", "-r", "--name-only", "HEAD"]).stdout.split()
            for f in sorted(files):
                if os.path.exists(os.path.join(rp, f)): continue
                if time.time() - t0 > budget:
                    have = sum(os.path.exists(os.path.join(rp, x)) for x in files); say(f"speech model {have}/{len(files)} parts - run `cv.py transcribe` again to continue"); return None
                r = sh(["git", "-C", rp, "checkout", "HEAD", "--", f], timeout=max(30, budget))
                if r.returncode: say("model part failed: " + r.stdout[-200:]); return None
            for base in ("medium-encoder.int8.onnx", "medium-decoder.int8.onnx", "medium-tokens.txt"):
                parts = sorted(glob.glob(os.path.join(rp, base + "*")))
                with open(os.path.join(md, base + ".tmp"), "wb") as w:
                    for p in parts: w.write(open(p, "rb").read())
                os.replace(os.path.join(md, base + ".tmp"), os.path.join(md, base))
            shutil.rmtree(rp, ignore_errors=True)
            if done(): return md
    # fallback: the original release (needs release-assets.githubusercontent.com, not open on every plan)
    r = sh(["bash", "-c", f"cd {md} && curl -sfSL --max-time {int(max(60, budget))} -o m.tar.bz2 {ASR_RELEASE} && tar xjf m.tar.bz2 --strip-components=1 --wildcards '*int8*' '*tokens*' && rm -f m.tar.bz2"])
    if done(): return md
    say("SPEECH MODEL NOT REACHABLE from this sandbox. Ask the user to paste the exact script text (one message), then run timings with --script.")
    return None
def cmd_transcribe(argv):
    """Speech-to-text with whisper-medium (good Tamil). Runs line by line on the pause-split timings, writes the text into timings.json."""
    d = proj(argv); j = pj(d)
    if not j.get("voice"): die("run timings <voice> first")
    lang = argv[0] if argv and not argv[0].startswith("-") else "ta"
    try: import sherpa_onnx
    except Exception:
        if sh([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "sherpa-onnx"]).returncode: die("cannot install sherpa-onnx - ask the user for the script text")
        import sherpa_onnx
    md = asr_model()
    if not md: return
    import numpy as np, soundfile as sf
    a16 = os.path.join(d, "out", "a16.wav"); sh([FF(), "-y", "-loglevel", "error", "-i", j["voice"], "-ar", "16000", "-ac", "1", a16])
    a, sr = sf.read(a16, dtype="float32")
    rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=os.path.join(md, "medium-encoder.int8.onnx"), decoder=os.path.join(md, "medium-decoder.int8.onnx"),
                                                     tokens=os.path.join(md, "medium-tokens.txt"), language=lang, task="transcribe", num_threads=os.cpu_count() or 2)
    T = json.load(open(os.path.join(d, "timings.json"))); rows = []; t0 = time.time()
    prev = {(round(s, 2), round(e, 2)): x for s, e, x in T["lines"] if x}
    for s, e, _ in T["lines"]:
        if (round(s, 2), round(e, 2)) in prev and T.get("asr"): rows.append((s, e, prev[(round(s, 2), round(e, 2))])); continue
        if time.time() - t0 > 170: rows.append((s, e, "")); continue
        segs = [(s, e)] if e - s < 26 else [(x, min(e, x + 25)) for x in np.arange(s, e, 25)]
        txt = []
        for s1, e1 in segs:                                   # silence padding stops the decoder truncating the line
            x = np.concatenate([a[int(max(0, s1 - .1) * sr):int((e1 + .15) * sr)], np.zeros(int(max(4.0, (e1 - s1) * 2.5) * sr), dtype="float32")])
            stx = rec.create_stream(); stx.accept_waveform(sr, x)
            fd = os.dup(2); nul = os.open(os.devnull, os.O_WRONLY); os.dup2(nul, 2)
            try: rec.decode_stream(stx)
            finally: os.dup2(fd, 2); os.close(nul); os.close(fd)
            txt.append(stx.result.text.strip())
        rows.append((s, e, " ".join(txt)))
    T["lines"] = rows; T["asr"] = True; save_timings(d, T)
    open(os.path.join(d, "script.txt"), "w", encoding="utf-8").write("\n".join(x for _, _, x in rows))
    left = sum(1 for _, _, x in rows if not x)
    for i, (s, e, x) in enumerate(rows): say(f"{i:2d} {s:6.2f}-{e:6.2f} {x}")
    if left: say(f"{left} line(s) still empty - run `cv.py transcribe` again to finish"); return
    say("machine transcript (whisper-medium). Fix obvious slips from context yourself; ask the user only if a number or a name is unclear.")

# ------------------------------------------------------------------ bake
def halftone(rgb):
    import numpy as np, cv2
    h, w = rgb.shape[:2]; lum = cv2.cvtColor(rgb, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); ang = np.deg2rad(35); cell = 7.0
    u = (xx * np.cos(ang) + yy * np.sin(ang)) / cell; v = (-xx * np.sin(ang) + yy * np.cos(ang)) / cell
    dd = np.sqrt((u - np.floor(u) - .5) ** 2 + (v - np.floor(v) - .5) ** 2)
    dot = np.clip(((0.16 + 0.42 * (1.0 - lum)) - dd) / 0.09, 0, 1)
    out = rgb.astype(np.float32) * (1 - (0.20 * dot)[..., None])
    out = np.clip(out + np.random.RandomState(5).normal(0, 7.0, (h, w, 1)).astype(np.float32), 0, 255)
    out = out * 0.88 + out.mean(axis=2, keepdims=True) * 0.12
    return np.clip(out * np.array([0.965, 0.985, 1.0], np.float32), 0, 255).astype(np.uint8)
def cutout(raw, out, name, noborder):
    import numpy as np, cv2
    im = cv2.copyMakeBorder(cv2.imread(raw, cv2.IMREAD_UNCHANGED), 40, 40, 40, 40, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    rgb, a = halftone(im[..., :3].copy()), im[..., 3]
    if noborder: back = a.copy()
    else:
        dil = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (37, 37)))
        cs, _ = cv2.findContours((dil > 40).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); back = np.zeros_like(a)
        for c in cs: cv2.fillPoly(back, [cv2.approxPolyDP(c, 7.0, True)], 255, lineType=cv2.LINE_AA)   # straight scissor facets
        back = np.maximum(back, a)
    paper = np.zeros_like(rgb); paper[:] = (226, 240, 246)
    paper = np.clip(paper.astype(np.float32) + np.random.RandomState(9).normal(0, 4, paper.shape[:2] + (1,)), 0, 255)
    af = (a.astype(np.float32) / 255.0)[..., None]
    cv2.imwrite(os.path.join(out, name + ".png"), np.dstack([(rgb * af + paper * (1 - af)).astype(np.uint8), back]), [cv2.IMWRITE_PNG_COMPRESSION, 3])
    shd = cv2.GaussianBlur(back, (0, 0), 9)
    cv2.imwrite(os.path.join(out, name + "_sh.png"), np.dstack([np.zeros_like(rgb), (shd.astype(np.float32) * 0.46).astype(np.uint8)]), [cv2.IMWRITE_PNG_COMPRESSION, 3])
def textures(out):
    import numpy as np, cv2
    rs = np.random.RandomState(1); W, H = 2880, 1620
    fine = cv2.GaussianBlur(rs.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 0.8) * 9
    low = cv2.resize(cv2.GaussianBlur(rs.normal(0, 1, (H // 8, W // 8)).astype(np.float32), (0, 0), 14), (W, H), interpolation=cv2.INTER_CUBIC) * 60
    fib = np.zeros((H, W), np.float32)
    for _ in range(2600):
        x, y = rs.randint(0, W), rs.randint(0, H); an = rs.uniform(0, np.pi); L = rs.randint(14, 70)
        cv2.line(fib, (x, y), (int(x + np.cos(an) * L), int(y + np.sin(an) * L)), float(rs.choice([-1, 1])) * rs.uniform(6, 16), 1, cv2.LINE_AA)
    cv2.imwrite(os.path.join(out, "fiber.jpg"), np.clip(232 + fine + low + cv2.GaussianBlur(fib, (0, 0), 0.7), 150, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 90])
    cv2.imwrite(os.path.join(out, "grain.png"), np.clip(238 + rs.normal(0, 11, (1080, 1920)), 170, 255).astype(np.uint8))
async def bake(d, force=False):
    from playwright.async_api import async_playwright
    out = os.path.join(d, "assets"); mf = os.path.join(out, "assets.json")
    meta = json.load(open(mf)) if os.path.exists(mf) else {}
    if not os.path.exists(os.path.join(out, "assets.js")): open(os.path.join(out, "assets.js"), "w").write("window.ASSETS={};")
    async with async_playwright() as pw:                                             # the film itself says which sprites it uses (templates add their own)
        br, pg, errs = await open_page(pw, d)
        try: await pg.wait_for_function("window.READY===true", timeout=40000)
        except Exception: await br.close(); die("page did not start: " + "; ".join(errs[:3]))
        used = await pg.evaluate("window.SPEC&&window.SPEC.scenes?[...new Set(window.SPEC.scenes.flatMap(s=>(s.items||[]).map(i=>i&&i.spr).filter(Boolean)))]:null")
        await br.close()
    if used is None: die("scenes.js: " + (errs[0] if errs else "FILM({...}) was not called"))
    hsh = hashlib.md5((open(os.path.join(d, "my_assets.js")).read() + open(os.path.join(d, "assets_lib.js")).read()).encode()).hexdigest()
    if meta.get("_hash") != hsh or force: meta = {"_hash": hsh}
    for f in ("map_land.js", "templates.js", "motion.js"):
        if not os.path.exists(os.path.join(d, f)): shutil.copy(os.path.join(ENG, f), os.path.join(d, f))
    if not os.path.exists(os.path.join(d, "timings.js")): open(os.path.join(d, "timings.js"), "w").write("window.TIMINGS={dur:0,lines:[]};")
    need = [n for n in sorted(used) if n not in meta]
    if not os.path.exists(os.path.join(out, "fiber.jpg")): textures(out)
    if need:
        raw = os.path.join(d, "out", "raw"); os.makedirs(raw, exist_ok=True)
        async with async_playwright() as pw:
            br, pg, errs = await open_page(pw, d, "assets.html", scale=2, vw=1000, vh=800)
            await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(500)
            if errs: await br.close(); die("my_assets.js: " + errs[0])
            lib = await pg.evaluate("window.ASSETS")
            bad = [n for n in need if n not in lib]
            if bad: await br.close(); die("unknown sprite(s): " + ", ".join(bad) + " - use a library name (SKILL.md) or define it in my_assets.js")
            for n in need:
                await pg.evaluate("n=>{document.querySelectorAll('.a').forEach(e=>e.style.display='none');document.getElementById(n).style.display='block'}", n)
                await pg.locator("#" + n).screenshot(path=os.path.join(raw, n + ".png"), omit_background=True)
            await br.close()
        for n in need:
            cutout(os.path.join(raw, n + ".png"), out, n, lib[n].get("nb")); meta[n] = {"w": lib[n]["w"], "h": lib[n]["h"], "pad": 20}
    json.dump(meta, open(mf, "w"))
    open(os.path.join(out, "assets.js"), "w").write("window.ASSETS=" + json.dumps({k: v for k, v in meta.items() if not k.startswith("_")}) + ";")

# ------------------------------------------------------------------ check / sheet
async def run_check(d):
    from playwright.async_api import async_playwright
    await bake(d)
    async with async_playwright() as pw:
        br, pg, meta = await open_film(pw, d)
        dur = meta["dur"]; runs = {}; t = 0.0
        while t < dur:
            for name, kind, val in await pg.evaluate("t=>lintAt(t)", t + 1e-3):
                r = runs.setdefault((name, kind), [])
                if r and t - r[-1][1] < 0.31: r[-1][1] = t; r[-1][2] = max(r[-1][2], val)
                else: r.append([t, t, val])
            t += 0.2
        await br.close()
    out = []
    for (name, kind), rr in runs.items():
        for a, b, v in rr:
            if b - a >= 0.5: out.append((a, f"{kind:7s} {a:5.1f}-{b + .2:5.1f}s  '{name}'  " + ({"crop": f"{v}px outside the frame", "tiny": f"only {v}px tall on screen (min 30)", "overlap": f"{v}% covered"}[kind])))
    ev = sorted(e["t"] for e in meta["events"])
    for i, (s, e) in enumerate(meta["voice"]):
        if not any(s - 0.3 <= x <= e for x in ev): out.append((s, f"empty   {s:5.1f}-{e:5.1f}s  voice line {i}: nothing new happens on screen"))
    pts = [0.0] + ev + [dur]
    for a, b in zip(pts, pts[1:]):
        if b - a > 2.4: out.append((a, f"static  {a:5.1f}-{b:5.1f}s  {b - a:.1f}s with no new motion (add a beat or a camera move + item)"))
    for i, sc in enumerate(meta["scenes"]):
        if sc["b"] - sc["a"] > 12 and sc.get("pan", 0) < 500 and sc.get("zoom", 1) < 1.5: out.append((sc["a"], f"long    scene {i} runs {sc['b'] - sc['a']:.0f}s on one board: split it or move the camera to a new area"))
    out.sort()
    for w in dict.fromkeys(meta.get("_warn", [])): out.insert(0, (0, "timing  " + w))
    say(f"{len(meta['scenes'])} scenes, {dur:.1f}s, {len(meta['events'])} events, {len(meta['voice'])} voice lines")
    for _, l in out[:30]: say(l)
    if len(out) > 30: say(f"... +{len(out) - 30} more")
    say("CHECK OK - next: cv.py review" if not out else f"{len(out)} issue(s) - fix in scenes.js, run check again")
    return meta
def cmd_check(argv): asyncio.run(run_check(proj(argv)))

async def run_sheet(d, times):
    import numpy as np, cv2
    from playwright.async_api import async_playwright
    await bake(d)
    async with async_playwright() as pw:
        br, pg, meta = await open_film(pw, d)
        if times == ["auto"]:
            v = meta["voice"]; ts = [min(e + 0.05, (v[i + 1][0] - 0.03) if i + 1 < len(v) else meta["dur"] - 0.05) for i, (s, e) in enumerate(v)] or [meta["dur"] * k / 9 for k in range(1, 9)]
            if len(ts) > 18: ts = [ts[round(k * (len(ts) - 1) / 17)] for k in range(18)]
        else: ts = [float(x) for x in times]
        tiles = []
        for t in ts:
            await pg.evaluate("t=>renderAt(t)", t)
            im = cv2.imdecode(np.frombuffer(await pg.screenshot(type="jpeg", quality=80), np.uint8), 1); im = cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA)
            cv2.rectangle(im, (0, 0), (96, 30), (255, 255, 255), -1); cv2.putText(im, f"{t:.1f}", (6, 23), 0, 0.75, (0, 0, 220), 2); tiles.append(im)
        await br.close()
    os.makedirs(os.path.join(d, "review"), exist_ok=True); paths = []
    for k in range(0, len(tiles), 9):
        g = tiles[k:k + 9]
        while len(g) % 3: g.append(np.zeros_like(tiles[0]))
        p = os.path.join(d, "review", f"sheet{k // 9}.jpg"); cv2.imwrite(p, np.vstack([np.hstack(g[r:r + 3]) for r in range(0, len(g), 3)]), [cv2.IMWRITE_JPEG_QUALITY, 82]); paths.append(p)
    say("look at: " + " ".join(paths))
def cmd_sheet(argv):
    d = proj(argv); asyncio.run(run_sheet(d, argv or ["auto"]))


# ------------------------------------------------------------------ review (3 rated passes, 24 fps)
RFPS = 24
FOCUS = {1: "LAYOUT - is every picture placed well: nothing cropped, no label on a face, no empty half-frame, hero object big and clear",
         2: "SYNC - under each tile is the line being spoken at that moment: does the picture show what the words say, at that moment",
         3: "FINAL - watch the whole film as a viewer: story clear, numbers right, the ending lands, nothing boring"}
PEN = {"crop": .6, "overlap": .5, "covers": .4, "tiny": .3, "margin": .1, "blank": .6, "empty": .5, "late": .3, "early": .2,
       "cutmid": .3, "static": .3, "long": .3, "thin": .3, "number": .3, "words": .2, "popwall": .6, "slaps": .2, "camstill": .3}
HARD = ("crop", "overlap", "blank", "empty")
def _hash(d): return hashlib.md5((open(os.path.join(d, "scenes.js"), "rb").read() + open(os.path.join(d, "my_assets.js"), "rb").read())).hexdigest()[:10]
def _rv(d, data=None):
    p = os.path.join(d, "review", "review.json")
    if data is None: return json.load(open(p)) if os.path.exists(p) else {"passes": []}
    os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(data, open(p, "w"), ensure_ascii=False, indent=1)
async def run_review(d, n):
    import numpy as np, cv2
    from playwright.async_api import async_playwright
    await bake(d)
    async with async_playwright() as pw:
        br, pg, meta = await open_film(pw, d)
        dur = meta["dur"]; runs = {}; k = 0
        while k / RFPS < dur:                                   # every frame at 24 fps
            t = k / RFPS + 1e-3
            for name, kind, val in await pg.evaluate("t=>reviewAt(t)", t):
                r = runs.setdefault((name, kind), [])
                if r and t - r[-1][1] < 1.5 / RFPS: r[-1][1] = t; r[-1][2] = max(r[-1][2], val) if kind != "margin" else min(r[-1][2], val)
                else: r.append([t, t, val])
            k += 1
        iss = []
        for (name, kind), rr in runs.items():
            for a, b, v in rr:
                need = {"blank": .5, "margin": .6, "covers": .5}.get(kind, .5)
                if b - a + 1 / RFPS < need: continue
                msg = {"crop": f"{v}px outside the frame", "tiny": f"only {v}px tall (min 30)", "overlap": f"{v}% of one label covered by another",
                       "covers": f"label hides {v}% of the picture", "margin": f"only {v}px from the edge (keep 40+)",
                       "blank": "nothing on screen"}[kind]
                iss.append((a, kind, f"{a:5.2f}-{b:5.2f}s '{name}' {msg}"))
        ev = sorted(meta["events"], key=lambda e: e["t"]); evt = [e["t"] for e in ev if e["kind"] != "cam"]; evc = [e["t"] for e in ev]; voice = meta["voice"]
        T = json.load(open(os.path.join(d, "timings.json"))) if os.path.exists(os.path.join(d, "timings.json")) else {"lines": []}
        texts = [x[2] for x in T.get("lines", [])]
        for i, (s0, e0) in enumerate(voice):
            first = [x for x in evt if s0 - 0.35 <= x <= e0]
            if not first: iss.append((s0, "empty", f"{s0:5.2f}-{e0:5.2f}s voice line {i}: nothing new on screen while it is spoken")); continue
            if first[0] > s0 + 0.7 and (e0 - s0) > 1.2: iss.append((s0, "late", f"{s0:5.2f}s voice line {i}: first new picture only at {first[0]:.2f}s ({first[0] - s0:.1f}s late) - put it on the spoken word"))
            early = [x for x in evt if s0 - 1.2 <= x < s0 - 0.35 and (i == 0 or x > voice[i - 1][1] + .05)]
            if early and not [x for x in evt if s0 - .35 <= x <= s0 + .8]: iss.append((s0, "early", f"{early[0]:5.2f}s picture for line {i} appears {s0 - early[0]:.1f}s before its words"))
        for i, (s0, e0) in enumerate(voice):
            if e0 - s0 < 1.0: continue
            nn = max([await pg.evaluate("t=>densityAt(t)", tt) for tt in (s0 + (e0 - s0) * .6, max(s0, e0 - .15))])
            if nn < 5: iss.append((s0, "thin", f"{s0:5.2f}s voice line {i}: only {nn} picture(s) on screen - fill the frame with what the line is about: a group, a flow, a pile, the things around the subject"))
        for sc in meta["scenes"][1:]:
            a = sc["a"]
            for i, (s0, e0) in enumerate(voice):
                if s0 + 0.35 < a < e0 - 0.35: iss.append((a, "cutmid", f"{a:5.2f}s scene cut in the middle of line {i} ({s0:.2f}-{e0:.2f}) - cut 0.1s before a line starts"))
        pts = [0.0] + evc + [dur]
        for a, b in zip(pts, pts[1:]):
            if b - a > 2.4: iss.append((a, "static", f"{a:5.2f}-{b:5.2f}s {b - a:.1f}s with no new motion"))
        for i, sc in enumerate(meta["scenes"]):
            if sc["b"] - sc["a"] > 12 and sc.get("pan", 0) < 500 and sc.get("zoom", 1) < 1.5: iss.append((sc["a"], "long", f"scene {i} runs {sc['b'] - sc['a']:.0f}s on one board"))
        MOT = ("move", "flip", "flipout", "say", "draw", "out_to", "out_fly", "grab", "count", "from", "bump", "confetti")
        def groups(ts):                                         # a burst of items (a grid, cut-out letters) counts once
            g = 0; last = -9
            for x in sorted(ts):
                if x - last > 0.3: g += 1
                last = x
            return g
        for i, sc in enumerate(meta["scenes"]):                # "gum gum" films: things only pop / slap in place, camera parked
            L = sc["b"] - sc["a"]
            if L < 2.5: continue
            es = [e for e in ev if e.get("scene") == i]
            pops = groups([e["t"] for e in es if e["kind"] in ("pop", "slap", "cut", "fade", "rise")]); mot = groups([e["t"] for e in es if e["kind"] in MOT])
            slaps = groups([e["t"] for e in es if e["kind"] == "slap"]); cammove = sc.get("pan", 0) >= 250 or sc.get("zoom", 1) >= 1.18
            if pops >= 3 and mot < 0.5 * pops: iss.append((sc["a"], "popwall", f"scene {i} ({sc['a']:.1f}s): {pops} things just appear, only {mot} travel/flip/change - make them move (from, keys, flipIn/Out, says, out:'to'/'fly')"))
            if slaps > max(2, L / 2): iss.append((sc["a"], "slaps", f"scene {i}: {slaps} slaps in {L:.0f}s - slap only the one statement, pop or flip the rest"))
            if not cammove and L > 6 and mot < 5: iss.append((sc["a"], "camstill", f"scene {i}: camera parked for {L:.0f}s - push in on the word being said or pan to the next idea"))
        spoken = " ".join(texts)
        sp_txt = open(os.path.join(d, "script.txt"), encoding="utf-8").read() if os.path.exists(os.path.join(d, "script.txt")) else spoken
        ok_nums = set(re.findall(r"\d+(?:\.\d+)?", re.sub(r"(?<=\d),(?=\d)", "", sp_txt)))
        seen = set()
        for e in ev:
            x = e.get("txt")
            if not x: continue
            if len(x.split()) > 5 and x not in seen: seen.add(x); iss.append((e["t"], "words", f"{e['t']:5.2f}s text '{x[:40]}' has {len(x.split())} words (max 4: show it, don't caption it)"))
            if ok_nums:
                for nm in re.findall(r"\d+(?:\.\d+)?", re.sub(r"(?<=\d),(?=\d)", "", x)):
                    if nm not in ok_nums and len(nm) > 1 and (x, nm) not in seen: seen.add((x, nm)); iss.append((e["t"], "number", f"{e['t']:5.2f}s number {nm} in '{x[:30]}' is not in the script - check the arithmetic"))
        iss.sort()
        score = 10.0
        for kind in PEN: score -= PEN[kind] * min(4, sum(1 for q in iss if q[1] == kind))
        score = max(0.0, round(score, 1)); hard = sum(1 for q in iss if q[1] in HARD)
        starts = [s["a"] for s in meta["scenes"]]
        def settle(x):                                       # never judge a frame caught in a scene change
            for a0 in starts:
                if a0 - .05 <= x < a0 + .5: return round(min(a0 + .9, dur - .05), 2)
            return round(x, 2)
        # ---- the pass's sheet
        if n == 1:
            ts = sorted({round(q[0] + .3, 2) for q in iss if q[1] in ("crop", "overlap", "covers", "stack", "tiny", "blank", "margin")})[:9]
            ts += [dur * (k + .5) / 9 for k in range(9 - len(ts))]; ts = sorted(ts)[:9]; caps = [""] * len(ts)
            ts = [settle(x) for x in ts]
        elif n == 2:
            idx = list(range(len(voice)))
            if len(idx) > 18: idx = [idx[round(k * (len(idx) - 1) / 17)] for k in range(18)]
            ts = []; caps = []
            for i in idx:
                s0, e0 = voice[i]; f = [x for x in evt if s0 - .35 <= x <= e0]; nx = voice[i + 1][0] if i + 1 < len(voice) else dur; tt = min(nx - .12, e0 + .25, (f[-1] if f else s0) + .4)
                ts.append(round(tt, 2)); caps.append(texts[i] if i < len(texts) else "")
        else:
            ts = [settle(dur * (k + .5) / 9) for k in range(9)]; caps = [""] * 9
        inv = []
        if n == 2:
            for t, cap in zip(ts, caps):
                v = await pg.evaluate("t=>visibleAt(t)", t); inv.append(f"{t:6.2f}  {cap[:60]}\n         on screen: {', '.join(dict.fromkeys(v))}")
        tiles = []
        for t, cap in zip(ts, caps):
            await pg.evaluate("t=>renderAt(t)", t)
            if cap: await pg.evaluate("c=>{let e=document.getElementById('revcap');if(!e){e=document.createElement('div');e.id='revcap';e.style.cssText='position:absolute;left:0;right:0;bottom:0;padding:18px 30px;background:rgba(0,0,0,.82);color:#fff;font:700 64px Anek Tamil,sans-serif;text-align:center;z-index:99;white-space:nowrap;overflow:hidden';document.body.appendChild(e)}e.textContent=c;e.style.display='block'}", cap)
            im = cv2.imdecode(np.frombuffer(await pg.screenshot(type="jpeg", quality=80), np.uint8), 1)
            await pg.evaluate("()=>{const e=document.getElementById('revcap');if(e)e.style.display='none'}")
            im = cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA)
            cv2.rectangle(im, (0, 0), (104, 30), (255, 255, 255), -1); cv2.putText(im, f"{t:.2f}", (6, 23), 0, 0.75, (0, 0, 220), 2); tiles.append(im)
        await br.close()
    paths = []; os.makedirs(os.path.join(d, "review"), exist_ok=True)
    for k in range(0, len(tiles), 9):
        g = tiles[k:k + 9]
        while len(g) % 3: g.append(np.zeros_like(tiles[0]))
        p = os.path.join(d, "review", f"pass{n}_{k // 9}.jpg"); cv2.imwrite(p, np.vstack([np.hstack(g[r:r + 3]) for r in range(0, len(g), 3)]), [cv2.IMWRITE_JPEG_QUALITY, 80]); paths.append(p)
    return iss, score, hard, paths, inv
def cmd_review(argv):
    d = proj(argv); R = _rv(d); P = R["passes"]; h = _hash(d)
    if P and P[-1].get("rating") is None: die(f"pass {P[-1]['n']} is not rated yet: cv.py rate <0-10> \"<what you saw>\"")
    if P and P[-1]["n"] >= 3 and P[-1]["hash"] == h and P[-1]["rating"] >= 8.5 and P[-1]["auto"] >= 8.5: say("3 passes done and rated - run: cv.py go"); return
    n = 1 if not P else min(3, P[-1]["n"] + 1)
    if P and P[-1]["n"] >= 3 and P[-1]["hash"] == h: say("pass 3 was rated below 8.5: fix scenes.js first, then review again"); return
    iss, score, hard, paths, inv = asyncio.run(run_review(d, n))
    P.append({"n": n, "hash": h, "auto": score, "hard": hard, "issues": len(iss), "rating": None}); _rv(d, R)
    say(f"PASS {n}/3  {FOCUS[n]}")
    for _, _, l in iss[:25]: say("  " + l)
    if len(iss) > 25: say(f"  ... +{len(iss) - 25} more")
    if inv:
        say("LOGIC - for every object: what is it, why is it here for these words, could a viewer misread it?")
        for l in inv: say("  " + l)
    say(f"AUTO SCORE {score}/10  ({len(iss)} issue(s), {hard} must-fix)")
    say("look at: " + " ".join(paths))
    say("then: cv.py rate <your score 0-10> \"<one line: what is good, what is wrong>\"   (8.5+ needed on pass 3; fix what you found before the next pass)")
def cmd_rate(argv):
    d = proj(argv); R = _rv(d); P = R["passes"]
    if not P or P[-1].get("rating") is not None: die("run cv.py review first")
    if not argv: die('usage: cv.py rate <0-10> "<note>"')
    try: v = float(argv[0])
    except ValueError: die('usage: cv.py rate <0-10> "<note>"')
    P[-1]["rating"] = max(0.0, min(10.0, v)); P[-1]["note"] = " ".join(argv[1:])[:300]; _rv(d, R)
    n = P[-1]["n"]; final = min(v, P[-1]["auto"])
    if n < 3: say(f"pass {n} rated {v}. Fix what you saw, then: cv.py review  (pass {n + 1}/3)")
    elif final >= 8.5 and P[-1]["hard"] == 0: say(f"pass 3 rated {v} (auto {P[-1]['auto']}): ready - cv.py go")
    else: say(f"pass 3 not good enough (you {v}, auto {P[-1]['auto']}, must-fix {P[-1]['hard']}): fix scenes.js, then cv.py review")
def gate(d):
    P = _rv(d)["passes"]; h = _hash(d)
    ok = P and P[-1]["n"] >= 3 and P[-1].get("rating") is not None and P[-1]["hash"] == h and min(P[-1]["rating"], P[-1]["auto"]) >= 8.5 and P[-1]["hard"] == 0
    if not ok:
        done = len({p["n"] for p in P if p.get("rating") is not None})
        die(f"not reviewed: {done}/3 rated passes on this version of scenes.js. Run cv.py review, look, cv.py rate - three times, 8.5+ at the end.")

# ------------------------------------------------------------------ render / sound / final
CH = 8.0
async def run_render(d, budget):
    from playwright.async_api import async_playwright
    t_start = time.time(); meta = await run_check_quiet(d); dur = meta["dur"]; n = int(-(-dur // CH)); out = os.path.join(d, "out")
    sig = hashlib.md5(open(os.path.join(d, "scenes.js"), "rb").read()).hexdigest()[:10]
    if pj(d).get("sig") != sig:
        for f in glob.glob(os.path.join(out, "c*.mp4")): os.remove(f)
        pj(d, sig=sig)
    todo = [k for k in range(n) if not os.path.exists(os.path.join(out, f"c{k:03d}.mp4"))]
    if not todo: return True
    async with async_playwright() as pw:
        br, pg, meta = await open_film(pw, d, scale=2)
        for k in todo:
            if time.time() - t_start > budget: await br.close(); say(f"render {n - len([x for x in todo if x >= k])}/{n} chunks - run `cv.py go` again to continue"); return False
            f0, f1 = round(k * CH * FPS), round(min(dur, (k + 1) * CH) * FPS); fin = os.path.join(out, f"c{k:03d}.mp4"); tmp = fin.replace(".mp4", ".part.mp4")
            ff = subprocess.Popen([FF(), "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-", "-vf", "scale=1080:1920:flags=lanczos", "-c:v", "libx264", "-crf", "19", "-maxrate", "7M", "-bufsize", "14M",
                                   "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
            for f in range(f0, f1):
                await pg.evaluate("t=>renderAt(t)", f / FPS + 1e-4); ff.stdin.write(await pg.screenshot(type="jpeg", quality=92, clip={"x":656,"y":0,"width":608,"height":1080}))
            ff.stdin.close()
            if ff.wait() != 0: await br.close(); die("ffmpeg failed on chunk %d" % k)
            os.replace(tmp, fin)
        await br.close()
    return True
async def run_check_quiet(d):
    from playwright.async_api import async_playwright
    await bake(d)
    async with async_playwright() as pw:
        br, pg, meta = await open_film(pw, d); await br.close()
    return meta
def cmd_go(argv):
    d = proj(argv); budget = 420
    gate(d)
    if "--budget" in argv: budget = float(argv[argv.index("--budget") + 1])
    if not asyncio.run(run_render(d, budget)): return
    meta = json.load(open(os.path.join(d, "meta.json"))); j = pj(d); out = os.path.join(d, "out")
    sys.path.insert(0, HERE); import cv_audio
    quiet = "--no-music" in argv
    lv = cv_audio.build(meta, j.get("voice"), os.path.join(out, "mix.wav"), music=not quiet)
    chunks = sorted(glob.glob(os.path.join(out, "c[0-9][0-9][0-9].mp4")))
    open(os.path.join(out, "list.txt"), "w").write("".join(f"file '{c}'\n" for c in chunks))
    dest = "/mnt/user-data/outputs" if os.path.isdir("/mnt/user-data/outputs") else out
    name = re.sub(r"[^\w .-]+", "", j.get("title") or j["name"]).strip() or "film"; final = os.path.join(dest, name + ".mp4"); tmp = os.path.join(out, "final.part.mp4")
    r = sh([FF(), "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(out, "list.txt"), "-i", os.path.join(out, "mix.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", tmp])
    if r.returncode: die("mux failed: " + r.stdout[-300:])
    shutil.move(tmp, final)
    say(f"FINAL {final}  {meta['dur']:.1f}s 1080x1920 30fps  {os.path.getsize(final) / 1e6:.0f} MB  | sound: {lv}")

def cmd_font(argv):
    """cv.py font <fontsource-package>   e.g. noto-sans-devanagari  (other scripts than Tamil/Latin)"""
    d = proj(argv)
    if not argv: die("usage: cv.py font <fontsource-package-name>")
    pkg = argv[0].replace("@fontsource/", "")
    if sh(["npm", "i", "--silent", "--prefix", d, "@fontsource/" + pkg]).returncode: die("npm could not install @fontsource/" + pkg)
    base = os.path.join(d, "node_modules", "@fontsource", pkg); links = "".join(f'<link rel="stylesheet" href="node_modules/@fontsource/{pkg}/{w}.css">' for w in ("400", "700", "800", "900") if os.path.exists(os.path.join(base, w + ".css")))
    if not links: links = f'<link rel="stylesheet" href="node_modules/@fontsource/{pkg}/index.css">'
    fam = re.search(r"font-family:\s*'([^']+)'", open(glob.glob(base + "/*.css")[0]).read()).group(1)
    for f in ("film.html", "assets.html"):
        p = os.path.join(d, f); h = open(p).read()
        if pkg not in h: open(p, "w").write(h.replace("</head>", links + "</head>"))
    say(f"font ready. In scenes.js add to FILM({{...}}):  fonts:['{fam}'], sample:'<a few letters of the script>', fontMap:{{sans:'{fam}',serif:'{fam}'}}")

CMDS = {"init": cmd_init, "timings": cmd_timings, "transcribe": cmd_transcribe, "check": cmd_check, "sheet": cmd_sheet, "review": cmd_review, "rate": cmd_rate, "go": cmd_go, "font": cmd_font}
if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in CMDS: say(__doc__); sys.exit(0)
    CMDS[sys.argv[1]](sys.argv[2:])
