"""Renders collage-style vertical (1080x1920, 30 fps) silent clips for the news Shorts fact cards.
usage (from pipeline): collage_clip.render(facts, workdir) -> [Path,...]; facts = [{"title","big","detail","dur"}]
Uses the paper-collage engine (tools/collage/engine); needs playwright+chromium, numpy, opencv (pip) and ffmpeg."""
import asyncio, json, os, re, shutil, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cv
cv.ENG = str(HERE / "engine")

SPR = [  # keyword -> library sprite (Tamil / English), first match wins
    (r"bank|வங்கி|rbi|ரிசர்வ்|repo|வட்டி|loan|கடன்", "bank"), (r"₹|rupee|ரூபாய்|crore|கோடி|budget|பட்ஜெட்|gdp|economy|பொருளாதார", "coins"),
    (r"rocket|isro|இஸ்ரோ|space|விண்", "rocket"), (r"satellite|செயற்கைக்கோள்", "satellite"), (r"moon|நிலவு|சந்திர", "moon"),
    (r"flag|கொடி|independence|சுதந்திர", "flag"), (r"court|நீதி|judg|constitution|அரசியலமைப்பு|சட்ட|law|article|பிரிவு", "book"),
    (r"health|medical|vaccine|தடுப்பூசி|மருத்துவ|disease|நோய்", "syringe"), (r"hospital|மருத்துவமனை", "hospital"),
    (r"school|education|கல்வி|student|மாணவ", "school"), (r"rain|monsoon|மழை|பருவ", "rain"), (r"river|water|நீர்|ஆறு|dam|அணை", "drop"),
    (r"tree|forest|காடு|environment|சுற்றுச்சூழல்|climate|காலநிலை", "tree"), (r"energy|power|மின்|solar|சூரிய", "lightning"),
    (r"temple|கோயில்|history|வரலாறு|ancient|பழங்கால", "temple"), (r"train|rail|ரயில்", "train"), (r"plane|flight|விமான", "plane"),
    (r"ship|port|துறைமுகம்|கப்பல்", "ship"), (r"farm|agri|விவசாய|crop|பயிர்", "seedling"), (r"award|prize|விருது|trophy|சாம்பியன்|cup|கோப்பை", "trophy"),
    (r"election|vote|தேர்தல்|வாக்கு", "stamp_ok"), (r"computer|digital|டிஜிட்டல்|ai|tech", "chip"), (r"map|border|எல்லை|state|மாநில|district|மாவட்ட", "oldmap"),
]
BOARDS = ["yel", "mint", "cream", "blue", "kraft"]
ENTERS = ["left", "up", "right", "down", "zoom"]
# when no keyword matches, pick from a neutral pool (never one fixed picture); the light bulb only for real "idea" topics
POOL = ["scroll", "book", "oldmap", "magnifier", "calendar", "trophy", "pillar", "globe", "flag", "gear", "target", "shield", "clock",
        "books", "hourglass", "key", "cart", "camera", "mic", "tower", "house", "factory", "school", "bus"]
PEOPLE = ["man_point", "woman_think", "man_teacher", "man_student", "man_reporter", "woman_happy", "man_think", "man_scientist", "woman_teacher"]
SPR2 = SPR + [(r"idea|யோசனை|innovation|புதுமை|invent|கண்டுபிடிப்பு", "bulb"), (r"police|காவல்|crime|குற்ற", "stamp_no"), (r"phone|mobile|app|செயலி|upi|யுபிஐ", "phone"),
              (r"sport|cricket|கிரிக்கெட்|olympic|ஒலிம்பிக்|football|போட்டி|match|game", "trophy"), (r"nobel|science|அறிவியல்|research|ஆய்வு", "atom"),
              (r"president|prime minister|பிரதமர்|ஜனாதிபதி|minister|அமைச்சர்|governor|ஆளுநர்", "crown"), (r"summit|conference|மாநாடு|meeting|கூட்டம்", "mic"),
              (r"book|நூல்|author|எழுத்தாளர்", "books"), (r"day|நாள்|anniversary|ஆண்டு|year", "calendar"), (r"scheme|திட்டம்|yojana|policy|கொள்கை", "scroll"),
              (r"road|சாலை|highway|bridge|பாலம்", "bus"), (r"fire|தீ|accident|விபத்து|disaster|பேரிடர்|cyclone|புயல்|flood|வெள்ளம்", "warning")]
def sprites_for(text, key=0, avoid=()):
    """(hero, second): keyword matches first, then a neutral pool picked by the text so cards differ; avoids the last pictures."""
    t = text.lower(); hit = []
    for pat, spr in SPR2:
        if re.search(pat, t) and spr not in hit: hit.append(spr)
    pool = [x for x in POOL if x not in avoid and x not in hit]
    h = sum(ord(c) for c in text) + key * 7
    while len(hit) < 2: hit.append(pool[(h + len(hit) * 5) % len(pool)])
    hero = hit[0] if hit[0] not in avoid else next((x for x in hit if x not in avoid), hit[0])
    second = next(x for x in hit if x != hero)
    return hero, second
def sprite_for(text): return sprites_for(text)[0]
def js(x): return json.dumps(x, ensure_ascii=False)
def _num(big):
    """('₹', 120, ' கோடி') when the big text starts with a plain integer worth rolling up, else None."""
    m = re.match(r"^\s*([^\d\s]{0,2})\s*(\d{1,7})\s*(\D{0,12})$", big or "")
    if not m or (not m.group(1) and not m.group(3) and 1900 <= int(m.group(2)) <= 2100): return None
    return m.group(1), int(m.group(2)), m.group(3).strip()
LAYOUTS = ["classic", "numfirst", "burst", "arrow", "rain", "say", "stack", "mark"]
def scene_js(i, at, d, f, lay="classic", board="yel", enter="left", prim="scroll", sec="book", person="man_point"):
    title = (f.get("title") or "").strip()[:60]; big = (f.get("big") or "").strip()[:22]; det = (f.get("detail") or "").strip()[:90]
    X = 960; q = lambda fr: round(at + d * fr, 2)
    fillers = [x for x in POOL if x not in (prim, sec)]
    A, B = {}, []
    for k, (px, py) in enumerate([(745, 140), (1175, 140), (735, 940), (1185, 940)]):
        A[f"x{k}"] = {"spr": fillers[(k * 3 + i * 5) % len(fillers)], "pos": [px, py], "w": 90, "at": round(at + .1 * k + .05, 2), "float": [0, 8, 2.5]}
    T = lambda y, size=60, fit=560, **kw: dict({"text": title, "pos": [X, y], "size": size, "fit": fit}, **kw)
    Dt = lambda y: {"text": det, "pos": [X, y], "size": 42, "fit": 560, "at": q(.6)}
    bsz = 1.0 if len(big) <= 5 else .78 if len(big) <= 8 else .62 if len(big) <= 12 else .5   # long words must stay on one line
    bigtxt = lambda y, size=120, **kw: dict({"text": big or " ", "pos": [X, y], "size": int(size * bsz), "fit": 540, "style": "red"}, **kw)
    n = _num(big)
    if lay.startswith("mix"):
        import random
        R_ = random.Random(lay)   # lay = "mix<seed>": every card gets its own recipe
        order = ["t", "h", "b", "d"]; R_.shuffle(order)
        hw = R_.choice([240, 270, 300, 330, 360]); heights = {"t": 150, "h": hw * .95, "b": 150 if len(big) <= 8 else 120, "d": 110}
        if not det: order.remove("d")
        gap = max(30, (960 - sum(heights[k] for k in order)) / max(1, len(order) - 1)); y = 70; ys = {}
        for k in order: ys[k] = int(y + heights[k] / 2); y += heights[k] + gap
        A["t"] = T(ys["t"], R_.choice([52, 56, 60, 64]), at=q(R_.choice([.1, .15, .3])))
        A["h"] = {"spr": R_.choice([prim, prim, person]) if i % 3 == 0 else prim, "pos": [X + R_.choice([-60, -30, 0, 0, 30, 60]), ys["h"]], "w": hw, "r": R_.choice([-6, -3, 0, 3, 6]), "at": q(R_.choice([.1, .2, .35]))}
        if "d" in ys: A["d"] = Dt(ys["d"])
        if n and R_.random() < .6:
            A["b"] = {"num": {"from": 0, "prefix": n[0], "suffix": (" " + n[2]) if n[2] else ""}, "pos": [X, ys["b"]], "size": int(120 * bsz), "fw": 540, "at": q(.3)}; B.append({"at": q(.35), "count": {"who": "b", "to": n[1], "dur": min(1.4, d * .35)}})
        else: A["b"] = bigtxt(ys["b"], 115, at=q(R_.choice([.3, .45, .6])))
        fx = [{"burst": {"from": "h", "spr": sec, "n": R_.choice([6, 8, 10]), "r": 240, "w": 90}}, {"rain": {"spr": sec, "n": 9, "dur": max(1.6, d * .7), "w": 85}}, {"stamp": {"who": "h", "kind": R_.choice(["ok", "ok", "no"])}},
              {"mark": {"who": "h", "kind": R_.choice(["circle", "tick"])}}, {"grow": {"who": "h", "to": 1.15}}, {"mark": {"who": "t", "kind": "underline"}}, {"shake": "b"}, {"bounce": "h"}]
        for e in R_.sample(fx, 3): B.append(dict(e, at=q(R_.choice([.3, .45, .6, .75]))))
    elif lay == "numfirst":
        if n: A["b"] = {"num": {"from": 0, "prefix": n[0], "suffix": (" " + n[2]) if n[2] else ""}, "pos": [X, 270], "size": int(130 * (1 if len(big) <= 7 else .75)), "fw": 560, "at": round(at + .15, 2)}; B.append({"at": q(.15), "count": {"who": "b", "to": n[1], "dur": min(1.4, d * .35)}})
        else: A["b"] = bigtxt(270, 130, at=round(at + .15, 2))
        A["h"] = {"spr": prim, "pos": [X, 600], "w": 310, "at": q(.2)}; A["t"] = T(800, 50, at=q(.35)); A["d"] = Dt(990)
        B += [{"at": q(.55), "stamp": {"who": "h", "kind": "ok"}}, {"at": q(.8), "bounce": "h"}]
    elif lay == "burst":
        A["t"] = T(240, at=round(at + .15, 2)); A["h"] = {"spr": prim, "pos": [X, 540], "w": 300, "at": q(.12)}; A["b"] = bigtxt(830, 110, at=q(.55)); A["d"] = Dt(975)
        B += [{"at": q(.3), "burst": {"from": "h", "spr": sec, "n": 9, "r": 250, "w": 95}}, {"at": q(.6), "shake": "b"}, {"at": q(.8), "bounce": "h"}]
    elif lay == "arrow":
        A["t"] = T(150, 54, at=round(at + .12, 2)); A["h"] = {"spr": prim, "pos": [X, 400], "w": 250, "at": q(.12)}; A["s"] = {"spr": sec, "pos": [X, 760], "w": 230, "at": q(.35)}
        A["d"] = Dt(985); B += [{"at": q(.4), "arrow": {"from": "h", "to": "s", "label": big[:14] or "", "curve": 70}}, {"at": q(.7), "bounce": "s"}]
    elif lay == "rain":
        A["t"] = T(250, at=round(at + .15, 2)); A["h"] = {"spr": prim, "pos": [X, 560], "w": 320, "at": q(.1)}; A["b"] = bigtxt(850, 115, at=q(.4)); A["d"] = Dt(985)
        B += [{"at": q(.12), "rain": {"spr": sec, "n": 10, "dur": max(1.6, d * .75), "w": 90}}, {"at": q(.5), "grow": {"who": "h", "to": 1.12}}, {"at": q(.7), "shake": "b"}]
    elif lay == "say":
        A["t"] = T(160, 54, at=round(at + .12, 2)); A["h"] = {"spr": person, "pos": [X, 640], "w": 340, "at": q(.12)}; A["d"] = Dt(985)
        B += [{"at": q(.35), "say": {"who": "h", "text": (big or title)[:24], "side": "up", "size": 62, "fit": 520, "style": "yel", "hold": True}}, {"at": q(.7), "bounce": "h"}]
        A["o"] = {"spr": prim, "pos": [1130, 380], "w": 170, "at": q(.5), "in": "pop"}
    elif lay == "stack":
        A["t"] = T(150, 54, at=round(at + .12, 2)); A["h"] = {"spr": prim, "pos": [X, 400], "w": 250, "at": q(.12)}
        flat = sec if sec in ("book", "books", "scroll", "coin", "coins", "note100", "calendar", "tag", "trophy", "gift") else ("book", "scroll", "calendar", "note100")[i % 4]
        A["k"] = {"stack": {"spr": flat, "n": 5, "w": 180, "at": q(.3)}, "pos": [X, 780]}; A["b"] = bigtxt(930, 100, at=q(.6)); A["d"] = Dt(1015)
        B += [{"at": q(.7), "bounce": "h"}]
    elif lay == "mark":
        A["b"] = bigtxt(220, 125, at=round(at + .15, 2)); A["h"] = {"spr": prim, "pos": [X, 560], "w": 300, "at": q(.15)}; A["t"] = T(790, 52, at=q(.4)); A["d"] = Dt(990)
        B += [{"at": q(.5), "mark": {"who": "h", "kind": "circle"}}, {"at": q(.65), "mark": {"who": "t", "kind": "underline"}}, {"at": q(.8), "shake": "b"}]
    else:  # classic
        A["t"] = T(250, at=round(at + .15, 2)); A["h"] = {"spr": prim, "pos": [X, 520], "w": 290, "at": round(at + .45, 2)}; A["b"] = bigtxt(830, at=q(.35)); A["d"] = Dt(985)
        B += [{"at": q(.2), "bounce": "h"}, {"at": q(.4), "shake": "b"}, {"at": q(.55), "mark": {"who": "t", "kind": "underline"}}, {"at": q(.75), "bounce": "h"}]
    if not big and "b" in A and "text" in A["b"]: A["b"]["text"] = " "
    return "S.stage(" + js({"at": round(at, 2), "board": board, "enter": enter, "dress": False, "actors": A, "beats": B}) + ")"
def render(facts, workdir):
    d = Path(workdir).resolve() / "collage"; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    for f in ("film.html", "engine.js", "assets.html", "assets_lib.js", "map_land.js", "templates.js", "motion.js"): shutil.copy(HERE / "engine" / f, d / f)
    shutil.copytree(HERE / "engine" / "fonts", d / "fonts"); (d / "assets").mkdir(); (d / "out").mkdir()
    (d / "my_assets.js").write_text("", encoding="utf-8"); json.dump({"name": "clips"}, open(d / "project.json", "w"))
    import random
    seed = os.environ.get("COLLAGE_SEED") or "".join((f.get("title") or "") for f in facts)
    rng = random.Random(seed + str(__import__("time").time() // 86400))
    lays = []
    if os.environ.get("COLLAGE_HAND", "0") != "1":   # unlimited: each card is composed from random parts; a few are the hand-made layouts
        hand = LAYOUTS[:]; rng.shuffle(hand)
        lays = [("mix%d" % rng.randrange(10**9)) if rng.random() < .75 else hand.pop() for _ in facts]
    while len(lays) < len(facts):   # every layout once before any repeats, never the same twice in a row
        perm = LAYOUTS[:]; rng.shuffle(perm)
        if lays and perm[0] == lays[-1]: perm.append(perm.pop(0))
        lays += perm
    boards = [b for b in BOARDS]; rng.shuffle(boards); enters = ENTERS[:]; rng.shuffle(enters)
    people = PEOPLE[:]; rng.shuffle(people)
    at, spans, scenes, used = 0.0, [], [], []
    for i, f in enumerate(facts):
        dur = float(f["dur"]); txt = " ".join([f.get("title") or "", f.get("big") or "", f.get("detail") or ""])
        prim, sec = sprites_for(txt, i, avoid=used[-4:]); used += [prim, sec]
        scenes.append(scene_js(i, at, dur, f, lays[i], boards[i % len(boards)], enters[i % len(enters)], prim, sec, people[i % len(people)]))
        print(f"collage card {i}: layout={lays[i]} hero={prim} second={sec}", flush=True)
        spans.append((at, at + dur)); at += dur
    total = at
    (d / "timings.js").write_text("window.TIMINGS=" + js({"dur": total, "lines": []}) + ";", encoding="utf-8")
    (d / "scenes.js").write_text("FILM({look:'collage', dress:['scroll','book','shield','pillar'], finalHit:%.2f,\n scenes:[\n %s\n ]});\n" % (total - .5, ",\n ".join(scenes)), encoding="utf-8")
    asyncio.run(cv.bake(str(d)))
    return asyncio.run(_render(d, spans))
async def _render(d, spans):
    from playwright.async_api import async_playwright
    outs = []
    async with async_playwright() as pw:
        br, pg, meta = await cv.open_film(pw, str(d), scale=2)
        for k, (t0, t1) in enumerate(spans):
            out = d / "out" / f"clip{k}.mp4"
            ff = subprocess.Popen([cv.FF(), "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-", "-vf", "scale=1080:1920:flags=lanczos",
                                   "-c:v", "libx264", "-crf", "21", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "30", str(out)], stdin=subprocess.PIPE)
            for f in range(round(t0 * 30), round(t1 * 30)):
                await pg.evaluate("t=>renderAt(t)", f / 30 + 1e-4)
                ff.stdin.write(await pg.screenshot(type="jpeg", quality=90, clip={"x": 656, "y": 0, "width": 608, "height": 1080}))
            ff.stdin.close()
            if ff.wait() != 0: raise RuntimeError("ffmpeg failed on collage clip %d" % k)
            outs.append(out)
        await br.close()
    return outs
if __name__ == "__main__":
    import time; t = time.time()
    facts = json.loads(sys.argv[2]) if len(sys.argv) > 2 else [{"title": "ககன்யான் திட்டம்", "big": "2027", "detail": "இந்தியாவின் முதல் மனித விண்வெளிப் பயணம்", "dur": 6}, {"title": "ரெப்போ வட்டி விகிதம்", "big": "6.5%", "detail": "ரிசர்வ் வங்கி மாற்றவில்லை", "dur": 6}]
    print(render(facts, sys.argv[1] if len(sys.argv) > 1 else "/tmp/cc"), round(time.time() - t), "s")
