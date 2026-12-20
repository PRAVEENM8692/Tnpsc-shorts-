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
def sprite_for(text):
    t = text.lower()
    for pat, spr in SPR:
        if re.search(pat, t): return spr
    return "bulb"
def js(x): return json.dumps(x, ensure_ascii=False)
def scene_js(i, at, d, f):
    title = (f.get("title") or "").strip()[:60]; big = (f.get("big") or "").strip()[:22]; det = (f.get("detail") or "").strip()[:90]
    spr = sprite_for(" ".join([title, big, det])); board = BOARDS[i % len(BOARDS)]; X = 960
    fill = ["scroll", "book", "shield", "pillar", "bulb", "trophy", "calendar", "magnifier"]
    fl = {f"x{k}": f"{{spr:'{fill[(k + i * 2) % len(fill)]}',pos:[{px},{py}],w:100,at:{at + .1 * k + .05:.2f},float:[0,8,2.5]}}" for k, (px, py) in enumerate([(745, 140), (1175, 140), (735, 880), (1185, 880)])}
    actors = ",\n    ".join(f"{k}:{v}" for k, v in fl.items())
    a = f"""{{at:{at:.2f}, board:{js(board)}, enter:{js(['left','up','right','down','zoom'][i % 5])}, dress:false,
  actors:{{ {actors},
    t:{{text:{js(title)},pos:[{X},250],size:60,fit:true,at:{at + .15:.2f}}},
    h:{{spr:{js(spr)},pos:[{X},520],w:290,at:{at + .45:.2f}}},
    b:{{text:{js(big)},pos:[{X},850],size:120,fit:true,style:'red',at:{at + d * .35:.2f}}},
    d:{{text:{js(det)},pos:[{X},980],size:44,fit:true,at:{at + d * .6:.2f}}} }},
  beats:[{{at:{at + d * .2:.2f},bounce:'h'}},{{at:{at + d * .4:.2f},shake:'b'}},{{at:{at + d * .55:.2f},mark:{{who:'t',kind:'underline'}}}},{{at:{at + d * .75:.2f},bounce:'h'}}] }}"""
    if not big: a = a.replace("b:{text:\"\"", "b:{text:\" \"")
    return "S.stage(" + a + ")"
def render(facts, workdir):
    d = Path(workdir).resolve() / "collage"; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    for f in ("film.html", "engine.js", "assets.html", "assets_lib.js", "map_land.js", "templates.js", "motion.js"): shutil.copy(HERE / "engine" / f, d / f)
    shutil.copytree(HERE / "engine" / "fonts", d / "fonts"); (d / "assets").mkdir(); (d / "out").mkdir()
    (d / "my_assets.js").write_text("", encoding="utf-8"); json.dump({"name": "clips"}, open(d / "project.json", "w"))
    at, spans, scenes = 0.0, [], []
    for i, f in enumerate(facts):
        dur = float(f["dur"]); scenes.append(scene_js(i, at, dur, f)); spans.append((at, at + dur)); at += dur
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
