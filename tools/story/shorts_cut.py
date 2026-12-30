"""Cut a vertical YouTube Short out of a finished long story video (owner's choice, 2026-11-17: option 1, cut from the long video).

usage: python tools/story/shorts_cut.py <video.mp4> <name> <first_shot> <last_shot> "<hook text>" <out.mp4>
 - shot boundaries are found from the hard cuts of the finished video (every shot is a new picture); it stops if the count
   does not match the script (shots + exam cards), so a wrong cut is never made.
 - result: 1080x1920, the 16:9 picture in the middle over a blurred copy of itself, the hook on top, the spoken line as a
   caption under the picture, and a "full video" strip at the bottom. Voice and music are kept as they are.
"""
import json, os, re, subprocess, sys, tempfile
from pathlib import Path

video, name, a, b, hook, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], Path(sys.argv[6])
data = json.loads(Path(f"tools/story/{name}.json").read_text(encoding="utf-8"))
shots = data["shots"]
total = len(shots) + len(data.get("exam_cards") or []) + 2   # script shots + intro card + exam cards + outro card
cuts = []
for thr in (0.1, 0.07, 0.05):   # a soft boundary between two similar pictures can fall under 0.1: retry lower until the count is exact
    p = subprocess.run(["ffmpeg", "-hide_banner", "-i", video, "-vf", f"select='gt(scene,{thr})',showinfo", "-an", "-f", "null", "-"],
                       capture_output=True, text=True)
    cuts = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", p.stderr)]
    if len(cuts) == total - 1:
        break
if len(cuts) != total - 1:
    sys.exit(f"found {len(cuts)} cuts but expected {total - 1}: refusing to cut")
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                           capture_output=True, text=True).stdout)
starts = [0.0] + cuts            # start of shot k (1-based) = starts[k-1]
ends = cuts + [dur]
b = min(b, len(shots))
if os.environ.get("META_MAXLEN"):   # Facebook / Instagram Reel: as many shots as fit under this many seconds (owner 2026-12-30: reels only, 1.5 min)
    while b > a and ends[b - 1] - starts[a - 1] > float(os.environ["META_MAXLEN"]):
        b -= 1
t0, t1 = starts[a - 1], ends[b - 1]
length = t1 - t0
print(f"shots {a}-{b}: {t0:.2f}s to {t1:.2f}s ({length:.1f}s)")
OUTRO_TEXT = "முழுமையான வீடியோவுக்கு ரிலேட்டட் லிங்கைப் பார்க்கவும்"   # owner 2026-11-24: spoken closing line, Shorts only (never in the long video)
if length > 55 and not os.environ.get("META_MAXLEN"):
    sys.exit("longer than 55 s (plus the closing voice line must stay under 60 s): pick fewer shots")
part = re.search(r"(\d+)$", name).group(1)
tmp = Path(tempfile.mkdtemp())
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
os.environ.setdefault("GEMINI_VOICE", "Charon")
import pipeline as P
outro_wav = tmp / "outro.wav"
if os.environ.get("META_ONLY"):   # only the clean Facebook / Instagram copy is wanted: no closing voice line needed (silent stand-in)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.2", str(outro_wav)], check=True)
else:
    P.make_voice(OUTRO_TEXT, str(outro_wav))
odur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(outro_wav)],
                            capture_output=True, text=True).stdout)
OUTRO_AT = length + 0.25           # the line starts right after the cut ends; the last picture is held while it is spoken
length = length + 0.25 + odur + 0.35
if length > 60 and not os.environ.get("META_MAXLEN"):
    sys.exit(f"Short with the closing voice line would be {length:.1f}s (>60): pick fewer shots")

def box(css, html):
    return f'<div style="{css}">{html}</div>'

CSS = """body{margin:0;width:1080px;height:1920px;background:transparent;font-family:'Noto Sans Tamil',sans-serif}
.t{position:absolute;left:40px;right:40px;top:150px;text-align:center;font-size:96px;font-weight:900;color:#ffd21f;line-height:1.2;
 text-shadow:5px 5px 0 #000,-5px 5px 0 #000,5px -5px 0 #000,-5px -5px 0 #000}
.c{position:absolute;left:50px;right:50px;top:1300px;text-align:center;font-size:54px;font-weight:800;color:#fff;line-height:1.35;
 text-shadow:4px 4px 0 #000,-4px 4px 0 #000,4px -4px 0 #000,-4px -4px 0 #000}
.card{position:absolute;left:0;top:0;width:1080px;height:1920px;background:linear-gradient(160deg,#0b1d3a 0%,#1b2f66 55%,#3b1560 100%)}
.brand{position:absolute;left:0;right:0;top:170px;text-align:center;font-size:76px;font-weight:900;color:#ffd21f;letter-spacing:2px}
.play{position:absolute;left:0;right:0;top:330px;text-align:center;font-size:150px;color:#fff;opacity:.9}
.rule{position:absolute;left:140px;right:140px;top:560px;height:6px;border-radius:3px;background:#ffd21f;opacity:.8}
.f{position:absolute;left:60px;right:60px;bottom:50px;text-align:center;font-size:44px;font-weight:900;color:#fff;background:#d81818;
 border:5px solid #fff;border-radius:26px;padding:14px 10px;line-height:1.3}"""
pages = [("hook", "")]   # owner 2026-11-18: no title text on the Short (it showed up as the auto thumbnail); the hook is only the YouTube title
for k in range(a, b + 1):
    pages.append((f"c{k}", f'<div class="c">{shots[k - 1]["nar"]}</div>'))
pages.append(("yt", '<div style="position:absolute;left:60px;right:60px;top:1560px;text-align:center;font-size:50px;font-weight:900;color:#fff;background:rgba(216,24,24,.92);border:5px solid #fff;border-radius:28px;padding:16px 12px;line-height:1.35">▶ முழு வீடியோ YouTube-ல<br>"TNPSC Bites" சேனலில் பாருங்கள்</div>'))   # Facebook / Instagram only: plain text, no YouTube logo or link (their rules)
pages.append(("foot", '<div class="card"><div class="brand">TNPSC Bites</div><div class="play">▶</div><div class="rule"></div></div>'))   # closing card (opaque); the words and buttons are drawn on it by cta.end_card_ass
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 1080, "height": 1920})
    for nm, html in pages:
        pg.set_content(f"<html><style>{CSS}</style><body>{html}</body></html>")
        pg.screenshot(path=str(tmp / f"{nm}.png"), omit_background=True)
    br.close()

inputs = ["-ss", f"{t0:.3f}", "-t", f"{OUTRO_AT:.3f}", "-i", video]
names = ["hook"] + [f"c{k}" for k in range(a, b + 1)] + ["foot"]
for nm in names:
    inputs += ["-i", str(tmp / f"{nm}.png")]
inputs += ["-i", str(outro_wav)]
AUDIO_IDX = len(names) + 1
fc = ("[0:v]split[bg][fg];[bg]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:6,eq=brightness=-0.18[b];"
      "[fg]scale=1080:-2[f];[b][f]overlay=0:(H-h)/2,tpad=stop_mode=clone:stop_duration=" + f"{length - OUTRO_AT:.3f}" + "[v0]")
last = "v0"
idx = 1
def add(png_idx, en, i):
    global fc, last
    fc += f";[{last}][{png_idx}:v]overlay=0:0:enable='{en}'[v{i}]"
    last = f"v{i}"
n = 1
add(1, f"between(t,0,{length:.3f})", n); n += 1                                 # hook, all the time
for k in range(a, b + 1):
    s0, s1 = starts[k - 1] - t0, ends[k - 1] - t0
    add(1 + (k - a) + 1, f"between(t,{s0:.3f},{s1:.3f})", n); n += 1
fc_clean, last_clean = fc, last   # the picture so far, without the closing card and the YouTube buttons (for Facebook / Instagram)
add(len(names), f"gte(t,{OUTRO_AT - 0.1:.3f})", n)                              # the closing card while the last line is spoken
# owner 2026-11-23: animated LIKE / SUBSCRIBE at the bottom - one by one in the middle, together again at the end (above the footer strip)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cta
cta_ass = tmp / "cta.ass"
cta.make_ass(cta_ass, 1080, 1920, length, y=1650, mid=(length * 0.40, 4.2) if length >= 20 else None, end=None, tamil=False)   # the closing card carries its own buttons
fc += f";[{last}]ass={cta_ass}[vc]"
last = "vc"
card_ass = tmp / "card.ass"
cta.end_card_ass(card_ass, 1080, 1920, OUTRO_AT - 0.1, length - OUTRO_AT + 0.1,
                 [["முழுமையான", "வீடியோவுக்கு"], ["ரிலேட்டட்", "லிங்கைப்"], ["பார்க்கவும்"]],
                 OUTRO_AT, odur, y_text=900, ys=[1260, 1430, 1600])
fc += f";[{last}]ass={card_ass}[vd]"
last = "vd"
fc += (f";[0:a]apad=whole_dur={length:.3f}[a0];[{AUDIO_IDX}:a]adelay={int(OUTRO_AT * 1000)}|{int(OUTRO_AT * 1000)},apad=whole_dur={length:.3f}[a1];"
       "[a0][a1]amix=inputs=2:normalize=0:duration=first[aout]")
subprocess.run(["ffmpeg", "-y", *inputs, "-filter_complex", fc, "-map", f"[{last}]", "-map", "[aout]",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                "-t", f"{length:.3f}", "-movflags", "+faststart", str(out)], check=True, capture_output=True)
if os.environ.get("META_PAGE_TOKEN"):   # a copy for the Facebook Page / Instagram: no LIKE / SUBSCRIBE buttons, no "see the related link" closing card
    try:
        out_meta = Path(str(out)).with_name(Path(str(out)).stem + "_meta.mp4")
        fc_clean += f";[{last_clean}][{AUDIO_IDX + 1}:v]overlay=0:0:enable='gte(t,{max(0.0, OUTRO_AT - 5):.3f})'[vy]"   # the last 5 s: "full video on YouTube" banner
        subprocess.run(["ffmpeg", "-y", *inputs, "-i", str(tmp / "yt.png"), "-filter_complex", fc_clean, "-map", "[vy]", "-map", "0:a",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                        "-t", f"{OUTRO_AT:.3f}", "-movflags", "+faststart", str(out_meta)], check=True, capture_output=True)
        print("facebook/instagram copy ready:", out_meta)
    except Exception as e:
        print("facebook/instagram copy skipped:", str(e)[:200])
print("short ready:", out, f"{out.stat().st_size // 1024} KB")
