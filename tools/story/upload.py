"""Makes the thumbnail for a finished story video and (UPLOAD=1) uploads the video to YouTube with title, description,
tags and the thumbnail. The video comes from the story's side branch (story-out for delhi1, story-<name> for the others). Privacy follows the YT_PRIVACY setting like the Shorts."""
import json
import base64, os, re, subprocess, sys
from pathlib import Path

sys.path.insert(0, ".")
import pipeline as P

NAME = os.environ.get("NAME") or "delhi1"
PLAYLIST = ("தமிழ்நாட்டு வரலாறு கதைகள் | Long Videos" if os.environ.get("NAME", "").startswith("tn")
            else "இந்திய அரசியலமைப்பு கதைகள் | Long Videos" if os.environ.get("NAME", "").startswith("con") else "இந்திய தேசிய இயக்கம் கதைகள் | Long Videos" if os.environ.get("NAME", "").startswith("nm") else "TNPSC வரலாறு கதைகள் | Long Videos")   # every Long story video goes into this one playlist (made when missing)
if os.environ.get("RESCHEDULE_IDS"):   # already-uploaded videos: change the time they go Public (PUBLISH_AT, UTC ISO); nothing else is done
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    yt = build("youtube", "v3", credentials=Credentials(None, refresh_token=P.env("YT_REFRESH_TOKEN"), token_uri="https://oauth2.googleapis.com/token",
               client_id=P.env("YT_CLIENT_ID"), client_secret=P.env("YT_CLIENT_SECRET"), scopes=["https://www.googleapis.com/auth/youtube.force-ssl"]))
    for v in os.environ["RESCHEDULE_IDS"].split(","):
        v = v.strip()
        if not v: continue
        st = yt.videos().list(part="status", id=v).execute()["items"][0]["status"]
        st["privacyStatus"] = "private"; st["publishAt"] = os.environ["PUBLISH_AT"]
        yt.videos().update(part="status", body={"id": v, "status": st}).execute()
        P.log(f"{v} will go Public at {os.environ['PUBLISH_AT']}")
    sys.exit(0)
if os.environ.get("DELETE_IDS"):   # remove the listed videos from the channel (owner asked)
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    yt = build("youtube", "v3", credentials=Credentials(None, refresh_token=P.env("YT_REFRESH_TOKEN"), token_uri="https://oauth2.googleapis.com/token",
               client_id=P.env("YT_CLIENT_ID"), client_secret=P.env("YT_CLIENT_SECRET"), scopes=["https://www.googleapis.com/auth/youtube.force-ssl"]))
    for v in os.environ["DELETE_IDS"].split(","):
        try:
            yt.videos().delete(id=v.strip()).execute(); P.log(f"deleted {v.strip()}")
        except Exception as e:
            P.log(f"delete FAILED {v.strip()}: {str(e)[:150]}")
    sys.exit(0)
if os.environ.get("PLAYLIST_ONLY_ID"):   # a video that is already on YouTube: only put it into the playlist, nothing else
    P.add_to_playlists(os.environ["PLAYLIST_ONLY_ID"].strip(), [PLAYLIST])
    sys.exit(0)
OUT = Path("out/story"); OUT.mkdir(parents=True, exist_ok=True)
VIDEO = OUT / f"{NAME}.mp4"
BRANCH = "story-out" if NAME == "delhi1" else f"story-{NAME}"
subprocess.run(["git", "fetch", "-q", "origin", BRANCH], check=True)
VIDEO.write_bytes(subprocess.run(["git", "show", f"FETCH_HEAD:{NAME}.mp4"], check=True, capture_output=True).stdout)
_tj = subprocess.run(["git", "show", f"FETCH_HEAD:{NAME}_timing.json"], capture_output=True)
TIMING_JSON = _tj.stdout.decode("utf-8") if _tj.returncode == 0 else ""


def add_captions(vid):
    """Tamil + English caption tracks (owner 2026-12-19). Never fails the upload."""
    try:
        from google.oauth2.credentials import Credentials
        from googleapiclient.discovery import build
        sys.path.insert(0, "tools/story")
        import captions
        yt = build("youtube", "v3", credentials=Credentials(None, refresh_token=P.env("YT_REFRESH_TOKEN"), token_uri="https://oauth2.googleapis.com/token",
                   client_id=P.env("YT_CLIENT_ID"), client_secret=P.env("YT_CLIENT_SECRET"), scopes=["https://www.googleapis.com/auth/youtube.force-ssl"]))
        data = json.loads(Path(f"tools/story/{NAME}.json").read_text(encoding="utf-8"))
        captions.add_tracks(yt, vid, data, TIMING_JSON, P.duration(VIDEO), OUT)
    except (Exception, SystemExit) as e:   # P.env() exits on a missing secret: never let that stop the upload
        P.log(f"captions skipped: {str(e)[:300]}")


if os.environ.get("CAPTIONS_ONLY_ID"):   # a video already on YouTube: only add its Tamil + English caption tracks
    add_captions(os.environ["CAPTIONS_ONLY_ID"].strip())
    sys.exit(0)


def upload_shorts(vid):
    # Owner's rule (2026-11-17): when a Long video is uploaded, its Shorts go up with it (same privacy), no separate approval.
    import json
    shorts = json.loads(Path(f"tools/story/{NAME}.json").read_text(encoding="utf-8")).get("shorts", []) if Path(f"tools/story/{NAME}.json").exists() else []
    for k, (a, b, hook, topic) in enumerate(shorts, 1):
        try:
            out = OUT / f"{NAME}_short{k}.mp4"
            subprocess.run([sys.executable, "tools/story/shorts_cut.py", str(VIDEO), NAME, str(a), str(b), hook, str(out)], check=True)
            sdesc = f"{topic} - {hook}\n\nமுழு வீடியோ: https://youtube.com/watch?v={vid}\n\nTNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள்.\n\n#Shorts #TNPSC #தமிழ்நாட்டுவரலாறு #TNPSCBites"
            m = out.with_name(out.stem + "_meta.mp4")
            if m.exists():
                P.META_COPY[str(out)] = m   # the Facebook / Instagram copy without the YouTube buttons
            sid = P.upload(out, f"{hook} | {topic} #Shorts", sdesc, ["TNPSC", "TNPSC Bites", "Tamil Nadu history", topic, "Shorts"], when=os.environ.get("PUBLISH_AT") or None)
            (OUT / "uploaded.txt").write_text(((OUT / "uploaded.txt").read_text() if (OUT / "uploaded.txt").exists() else "") + f"\nshort{k}: https://youtube.com/shorts/{sid}")
        except Exception as e:   # a failed Short never undoes the Long video
            P.log(f"short {k} skipped: {e}")

if os.environ.get("SHORT_THUMB_FIX"):   # "k:videoId,..." - replace a rollout thumbnail on a Short with a clean frame of the Short itself (no text)
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    import seo_meta
    yt = build("youtube", "v3", credentials=Credentials(None, refresh_token=P.env("YT_REFRESH_TOKEN"), token_uri="https://oauth2.googleapis.com/token",
               client_id=P.env("YT_CLIENT_ID"), client_secret=P.env("YT_CLIENT_SECRET"), scopes=["https://www.googleapis.com/auth/youtube.force-ssl"]))
    _sh = json.loads(Path(f"tools/story/{NAME}.json").read_text(encoding="utf-8"))["shorts"]
    for item in os.environ["SHORT_THUMB_FIX"].split(","):
        k, vid_ = item.split(":"); a, b, hook, topic = _sh[int(k) - 1]
        out = OUT / f"{NAME}_fix{k}.mp4"; jpg = OUT / f"{NAME}_fix{k}.jpg"
        subprocess.run([sys.executable, "tools/story/shorts_cut.py", str(VIDEO), NAME, str(a), str(b), hook, str(out)], check=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "1.0", "-i", str(out), "-frames:v", "1", "-q:v", "2", str(jpg)], check=True)
        P.log(f"clean thumbnail for {vid_}: {seo_meta.set_thumbnail(yt, vid_, jpg)}")
    sys.exit(0)
if os.environ.get("SHORTS_ONLY_ID"):   # Long video already on YouTube: only cut and upload its Shorts
    upload_shorts(os.environ["SHORTS_ONLY_ID"].strip())
    sys.exit(0)


def pic(n):   # picture n from the story-out branch (whole square one if it exists, else the first cropped one)
    for folder in ("sq", "old", "img"):
        r = subprocess.run(["git", "show", f"FETCH_HEAD:{folder}/{n:02d}.jpg"], capture_output=True)
        if r.returncode == 0 and len(r.stdout) > 5000:
            return "data:image/jpeg;base64," + base64.b64encode(r.stdout).decode()
    raise SystemExit(f"picture {n} not found")


DAILY = bool(re.fullmatch(r"d\d+", NAME))   # daily Long videos (d001, d002 ...): title/description/tags come from the episode json "meta"
if DAILY:
    _m = json.loads(Path(f"tools/story/{NAME}.json").read_text(encoding="utf-8"))["meta"]
    LEFT = MID = RIGHT = pic(1); BIG, SUB = _m.get("thumb_big", _m["title"][:24]), _m.get("thumb_sub", "TNPSC Bites")
elif NAME == "delhi1":
    LEFT, RIGHT, BIG, SUB = pic(3), pic(17), "அடிமை ➜ அரசன்!", "டெல்லி சுல்தானியம் | பகுதி 1"
elif NAME == "delhi3":   # the scholar-king (left, grey) and the long march of a whole city (right)
    LEFT, RIGHT, BIG, SUB = pic(1), pic(25), "மேதையா? முட்டாளா?", "டெல்லி சுல்தானியம் | பகுதி 3"
elif NAME == "delhi4":   # the proud last sultan (left, grey) and the man who ended the sultanate (right)
    LEFT, RIGHT, BIG, SUB = pic(45), pic(43), "ஒரே நாளில் முடிந்தது!", "டெல்லி சுல்தானியம் | பகுதி 4"
elif NAME == "tn1":   # three kings, three panels: Chera bow, Chola tiger, Pandya fish
    LEFT, RIGHT, BIG, SUB = pic(6), pic(8), "மூவேந்தர்?", "தமிழ்நாட்டு வரலாறு | பகுதி 1"
    MID = pic(7)
elif NAME == "tn2":   # half dark, half light: the mysterious Kalabhras (left) and the Mamallapuram monuments (right)
    import json as _json
    _t = _json.loads(Path("tools/story/tn2.json").read_text(encoding="utf-8"))["thumb"]
    LEFT, RIGHT, BIG, SUB = pic(_t[0]), pic(_t[1]), "இருண்ட காலமா?", "தமிழ்நாட்டு வரலாறு | பகுதி 2"
elif NAME == "tn3":   # tn3: whole temple picture behind, king in a tilted gold frame on the right, big "no crane?" question on the left
    import json as _json
    _t = _json.loads(Path("tools/story/tn3.json").read_text(encoding="utf-8"))["thumb"]
    LEFT, RIGHT, BIG, SUB = pic(_t[0]), pic(_t[1]), "கிரேன் இல்லாமல்?", "தமிழ்நாட்டு வரலாறு | பகுதி 3"
elif NAME == "tn4":   # tn4: two stacked wide pictures (the Ganga march above, the fleet below) split by a slanted red band with the headline
    import json as _json
    _t = _json.loads(Path("tools/story/tn4.json").read_text(encoding="utf-8"))["thumb"]
    LEFT, RIGHT, BIG, SUB = pic(_t[0]), pic(_t[2]), "கங்கை ➜ கடாரம்", "தமிழ்நாட்டு வரலாறு | பகுதி 4"
elif NAME == "tn5":   # tn5: one big palace picture, headline on the left, three round portraits (Pandyas, Nayaks, Marathas) in gold rings along the bottom
    import json as _json
    _t = _json.loads(Path("tools/story/tn5.json").read_text(encoding="utf-8"))["thumb"]
    LEFT, MID, RIGHT, BIG, SUB = pic(_t[0]), pic(_t[1]), pic(_t[2]), "மதுரையை ஆண்ட சுல்தான்?", "தமிழ்நாட்டு வரலாறு | பகுதி 5"
elif NAME == "tn6":   # tn6: red headline band on top, two tilted white-framed pictures (Velu Nachiyar, Kattabomman), V.O.C. in a round badge between them
    import json as _json
    _t = _json.loads(Path("tools/story/tn6.json").read_text(encoding="utf-8"))["thumb"]
    LEFT, MID, RIGHT, BIG, SUB = pic(_t[0]), pic(_t[1]), pic(_t[2]), "தூக்குமேடை வரை?", "தமிழ்நாட்டு வரலாறு | பகுதி 6 | இறுதி"
elif NAME == "con1":   # con1: big framed portrait on the left, three-line headline on the right, round pen picture, navy background
    import json as _json
    _t = _json.loads(Path("tools/story/con1.json").read_text(encoding="utf-8"))["thumb"]
    LEFT, MID, RIGHT, BIG, SUB = pic(_t[0]), pic(_t[1]), pic(_t[2]), "", "இந்திய அரசியலமைப்பு | பகுதி 1"
elif NAME == "con2":   # con2: full-width courtroom picture, dark fade on the left with a two-line headline, gold 7-6 badge, round inset of Kesavananda Bharati
    import json as _json
    _t = _json.loads(Path("tools/story/con2.json").read_text(encoding="utf-8"))["thumb"]
    LEFT, MID, RIGHT, BIG, SUB = pic(_t[0]), pic(_t[1]), pic(_t[2]), "", "இந்திய அரசியலமைப்பு | பகுதி 2 | முகவுரை"
elif NAME == "con3":   # con3: split layout - big passport picture left with a red stamp, golden-triangle picture right-top, verdict picture right-bottom, headline band across the bottom
    import json as _json
    _t = _json.loads(Path("tools/story/con3.json").read_text(encoding="utf-8"))["thumb"]
    LEFT, MID, RIGHT, BIG, SUB = pic(_t[0]), pic(_t[1]), pic(_t[2]), "", "இந்திய அரசியலமைப்பு | பகுதி 3 | அடிப்படை உரிமைகள்"
elif NAME == "con4":   # con4: the owner supplies the thumbnail (ChatGPT); this simple layout is only the fallback preview
    import json as _json
    _t = _json.loads(Path("tools/story/con4.json").read_text(encoding="utf-8"))["thumb"]
    LEFT, MID, RIGHT, BIG, SUB = pic(_t[0]), pic(_t[1]), pic(_t[2]), "கோர்ட்டில் கேட்க முடியாத சட்டம்!", "இந்திய அரசியலமைப்பு | பகுதி 4 | வழிகாட்டு நெறிகள்"
elif NAME == "con5":   # con5: the owner supplies the thumbnail (ChatGPT); this simple layout is only the fallback preview
    import json as _json
    _t = _json.loads(Path("tools/story/con5.json").read_text(encoding="utf-8"))["thumb"]
    LEFT, MID, RIGHT, BIG, SUB = pic(_t[0]), pic(_t[1]), pic(_t[2]), "அரசியலமைப்பை மாற்ற முடியுமா?", "இந்திய அரசியலமைப்பு | பகுதி 5 | இறுதிப் பகுதி"
elif NAME in ("nm1", "nm2", "nm3", "nm4", "nm5", "nm6"):   # owner supplies the thumbnail (ChatGPT); this simple layout is only the fallback preview
    import json as _json
    _t = _json.loads(Path(f"tools/story/{NAME}.json").read_text(encoding="utf-8"))["thumb"]
    LEFT, MID, RIGHT = pic(_t[0]), pic(_t[1]), pic(_t[2])
    BIG, SUB = (("1857-க்கு 51 வருஷம் முன்பே!", "இந்திய தேசிய இயக்கம் | பகுதி 1 | வேலூர் கலகம்") if NAME == "nm1"
                else ("ஒரு தோட்டா, ஒரு பேரரசு!", "இந்திய தேசிய இயக்கம் | பகுதி 2 | 1857 புரட்சி") if NAME == "nm2"
                else ("கப்பலோட்டிய தமிழன்!", "இந்திய தேசிய இயக்கம் | பகுதி 3 | வ.உ.சி.") if NAME == "nm3"
                else ("ஒரு சிட்டிகை உப்பு!", "இந்திய தேசிய இயக்கம் | பகுதி 5 | உப்புச் சத்தியாகிரகம்") if NAME == "nm5"
                else ("செய் அல்லது செத்து மடி!", "இந்திய தேசிய இயக்கம் | பகுதி 6 | இறுதிப் பகுதி") if NAME == "nm6"
                else ("மதுரையில் மாறிய காந்தி!", "இந்திய தேசிய இயக்கம் | பகுதி 4 | காந்தி காலம்"))
else:   # delhi2: the gentle old king (left, grey) and the man who killed him (right)
    LEFT, RIGHT, BIG, SUB = pic(11), pic(6), "மாமனாரையே கொன்றான்!", "டெல்லி சுல்தானியம் | பகுதி 2"
BOY, KING = LEFT, RIGHT
HTML = f"""<html><style>
body{{margin:0;width:1280px;height:720px;position:relative;overflow:hidden;font-family:'Noto Sans Tamil',sans-serif;background:#111}}
.l,.r{{position:absolute;top:0;height:720px;background-size:cover;background-position:center}}
.l{{left:0;width:660px;background-image:url({BOY});filter:grayscale(.85) contrast(1.1) brightness(.8);clip-path:polygon(0 0,100% 0,82% 100%,0 100%)}}
.r{{right:0;width:700px;background-image:url({KING});filter:saturate(1.35) contrast(1.08);clip-path:polygon(18% 0,100% 0,100% 100%,0 100%)}}
.shade{{position:absolute;left:0;right:0;bottom:0;height:330px;background:linear-gradient(transparent,rgba(0,0,0,.88))}}
.t{{position:absolute;left:0;right:0;bottom:92px;text-align:center;font-size:{140 if NAME == 'delhi1' else 118}px;font-weight:900;color:#ffd21f;line-height:1.1;
 text-shadow:5px 5px 0 #000,-5px 5px 0 #000,5px -5px 0 #000,-5px -5px 0 #000,0 10px 24px rgba(0,0,0,.8)}}
.s{{position:absolute;left:0;right:0;bottom:24px;text-align:center;font-size:48px;font-weight:800;color:#fff;
 text-shadow:3px 3px 0 #000,-3px 3px 0 #000,3px -3px 0 #000,-3px -3px 0 #000}}
.b{{position:absolute;left:26px;top:24px;background:#e11d1d;color:#fff;font-size:44px;font-weight:900;padding:6px 26px;border-radius:12px;
 border:4px solid #fff;font-family:'DejaVu Sans',sans-serif}}
.q{{position:absolute;left:50%;top:150px;transform:translateX(-50%) rotate(-8deg);font-size:120px;font-weight:900;color:#fff;
 background:#e11d1d;border:6px solid #fff;border-radius:50%;width:150px;height:150px;line-height:146px;text-align:center;
 font-family:'DejaVu Sans',sans-serif;box-shadow:0 8px 20px rgba(0,0,0,.6)}}
</style><body><div class="l"></div><div class="r"></div><div class="shade"></div>
<div class="b">TNPSC</div><div class="q">&#10140;</div>
<div class="t">{BIG}</div><div class="s">{SUB}</div></body></html>"""
HTML2 = f"""<html><style>
body{{margin:0;width:1280px;height:720px;position:relative;overflow:hidden;font-family:'Noto Sans Tamil',sans-serif;background:#111}}
.bg{{position:absolute;inset:0;background:url({RIGHT}) center/cover;filter:saturate(1.25) contrast(1.1)}}
.vig{{position:absolute;inset:0;background:radial-gradient(ellipse at 60% 40%,transparent 35%,rgba(0,0,0,.65) 100%)}}
.rib{{position:absolute;left:0;right:0;bottom:0;height:250px;background:linear-gradient(transparent,rgba(0,0,0,.92) 45%)}}
.yr{{position:absolute;left:34px;top:26px;font-family:'DejaVu Sans',sans-serif;font-size:190px;font-weight:900;color:#ffd21f;line-height:1;
 text-shadow:7px 7px 0 #b3121b,-4px -4px 0 #000,4px -4px 0 #000,-4px 4px 0 #000,0 14px 26px rgba(0,0,0,.8)}}
.in{{position:absolute;right:46px;top:34px;width:290px;height:290px;border-radius:50%;background:url({LEFT}) center/cover;border:9px solid #e11d1d;
 box-shadow:0 0 0 6px #fff,0 12px 30px rgba(0,0,0,.7);filter:grayscale(.9) contrast(1.15)}}
.cr{{position:absolute;right:56px;top:304px;width:270px;text-align:center;background:#e11d1d;color:#fff;font-size:34px;font-weight:900;padding:4px 0;border-radius:10px;border:4px solid #fff}}
.t{{position:absolute;left:30px;right:30px;bottom:74px;text-align:left;font-size:104px;font-weight:900;color:#fff;line-height:1.1;
 text-shadow:5px 5px 0 #000,-5px 5px 0 #000,5px -5px 0 #000,-5px -5px 0 #000}}
.s{{position:absolute;left:30px;bottom:18px;font-size:44px;font-weight:800;color:#ffd21f;text-shadow:3px 3px 0 #000,-3px 3px 0 #000,3px -3px 0 #000,-3px -3px 0 #000}}
.b{{position:absolute;right:30px;bottom:22px;background:#e11d1d;color:#fff;font-size:40px;font-weight:900;padding:4px 22px;border-radius:12px;border:4px solid #fff;font-family:'DejaVu Sans',sans-serif}}
</style><body><div class="bg"></div><div class="vig"></div><div class="rib"></div>
<div class="yr">1526</div><div class="in"></div><div class="cr">கடைசி சுல்தான்</div>
<div class="t">{BIG}</div><div class="s">{SUB}</div><div class="b">TNPSC</div></body></html>"""
HTML3 = f"""<html><style>
body{{margin:0;width:1280px;height:720px;position:relative;overflow:hidden;font-family:'Noto Sans Tamil',sans-serif;background:#111}}
.p{{position:absolute;top:0;height:720px;width:440px;background-size:cover;background-position:center;filter:saturate(1.3) contrast(1.08)}}
.p1{{left:0;background-image:url({LEFT if NAME == 'tn1' else ''});box-shadow:inset 0 0 0 0 #000}}
.p2{{left:420px;background-image:url({MID if NAME == 'tn1' else ''})}}
.p3{{left:840px;background-image:url({RIGHT})}}
.tint1{{position:absolute;left:0;top:0;width:440px;height:720px;background:linear-gradient(transparent 45%,rgba(20,120,50,.75))}}
.tint2{{position:absolute;left:420px;top:0;width:440px;height:720px;background:linear-gradient(transparent 45%,rgba(190,25,25,.75))}}
.tint3{{position:absolute;left:840px;top:0;width:440px;height:720px;background:linear-gradient(transparent 45%,rgba(20,70,190,.75))}}
.d1,.d2{{position:absolute;top:0;width:14px;height:720px;background:#fff;transform:skewX(-6deg)}}
.d1{{left:426px}}.d2{{left:846px}}
.n{{position:absolute;bottom:128px;width:440px;text-align:center;font-size:70px;font-weight:900;color:#fff;text-shadow:4px 4px 0 #000,-4px 4px 0 #000,4px -4px 0 #000,-4px -4px 0 #000}}
.t{{position:absolute;left:0;right:0;top:22px;text-align:center;font-size:130px;font-weight:900;color:#ffd21f;line-height:1.1;
 text-shadow:6px 6px 0 #000,-6px 6px 0 #000,6px -6px 0 #000,-6px -6px 0 #000,0 10px 24px rgba(0,0,0,.8)}}
.s{{position:absolute;left:0;right:0;bottom:22px;text-align:center;font-size:46px;font-weight:800;color:#fff;text-shadow:3px 3px 0 #000,-3px 3px 0 #000,3px -3px 0 #000,-3px -3px 0 #000}}
.b{{position:absolute;left:24px;bottom:24px;background:#e11d1d;color:#fff;font-size:38px;font-weight:900;padding:4px 20px;border-radius:12px;border:4px solid #fff;font-family:'DejaVu Sans',sans-serif}}
</style><body><div class="p p1"></div><div class="p p2"></div><div class="p p3"></div><div class="tint1"></div><div class="tint2"></div><div class="tint3"></div>
<div class="d1"></div><div class="d2"></div>
<div class="n" style="left:0">சேரன்</div><div class="n" style="left:420px">சோழன்</div><div class="n" style="left:840px">பாண்டியன்</div>
<div class="t">{BIG}</div><div class="s">{SUB}</div></body></html>"""
HTML4 = f"""<html><style>
body{{margin:0;width:1280px;height:720px;position:relative;overflow:hidden;font-family:'Noto Sans Tamil',sans-serif;background:#000}}
.l{{position:absolute;left:0;top:0;width:800px;height:720px;background:url({LEFT}) center/cover;filter:grayscale(.9) brightness(.55) contrast(1.25);clip-path:polygon(0 0,100% 0,62% 100%,0 100%)}}
.r{{position:absolute;right:0;top:0;width:800px;height:720px;background:url({RIGHT}) center/cover;filter:saturate(1.45) brightness(1.12) contrast(1.08);clip-path:polygon(38% 0,100% 0,100% 100%,0 100%)}}
.glow{{position:absolute;left:560px;top:0;width:120px;height:720px;background:linear-gradient(90deg,transparent,rgba(255,225,120,.9),transparent);transform:skewX(-9deg);filter:blur(10px)}}
.shade{{position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(transparent,rgba(0,0,0,.9))}}
.q{{position:absolute;left:46px;top:30px;font-family:'DejaVu Sans',sans-serif;font-size:300px;font-weight:900;color:#ff3030;line-height:1;text-shadow:6px 6px 0 #000,0 0 40px rgba(255,40,40,.7)}}
.t{{position:absolute;left:0;right:0;bottom:84px;text-align:center;font-size:122px;font-weight:900;color:#ffd21f;line-height:1.1;
 text-shadow:6px 6px 0 #000,-6px 6px 0 #000,6px -6px 0 #000,-6px -6px 0 #000,0 10px 24px rgba(0,0,0,.8)}}
.s{{position:absolute;left:0;right:0;bottom:22px;text-align:center;font-size:44px;font-weight:800;color:#fff;text-shadow:3px 3px 0 #000,-3px 3px 0 #000,3px -3px 0 #000,-3px -3px 0 #000}}
.b{{position:absolute;right:26px;top:24px;background:#e11d1d;color:#fff;font-size:42px;font-weight:900;padding:5px 24px;border-radius:12px;border:4px solid #fff;font-family:'DejaVu Sans',sans-serif}}
</style><body><div class="l"></div><div class="r"></div><div class="glow"></div><div class="shade"></div>
<div class="q">?</div><div class="b">TNPSC</div><div class="t">{BIG}</div><div class="s">{SUB}</div></body></html>"""
HTML5 = f"""<html><style>
body{{margin:0;width:1280px;height:720px;position:relative;overflow:hidden;font-family:'Noto Sans Tamil',sans-serif;background:#000}}
.bg{{position:absolute;inset:0;background:url({LEFT}) center/cover;filter:saturate(1.3) brightness(.7) contrast(1.15)}}
.fade{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.88) 0%,rgba(0,0,0,.55) 48%,rgba(0,0,0,0) 75%)}}
.k{{position:absolute;right:46px;top:70px;width:470px;height:560px;background:url({RIGHT}) center/cover;border:10px solid #ffd21f;border-radius:18px;transform:rotate(4deg);box-shadow:0 0 50px rgba(255,200,40,.6),12px 14px 0 rgba(0,0,0,.6);filter:saturate(1.2) contrast(1.05)}}
.t1,.t2{{position:absolute;left:44px;font-size:150px;font-weight:900;line-height:1.05;text-shadow:7px 7px 0 #000,-7px 7px 0 #000,7px -7px 0 #000,-7px -7px 0 #000}}
.t1{{top:150px;color:#fff}} .t2{{top:315px;color:#ffd21f}}
.h{{position:absolute;left:44px;bottom:112px;background:#e11d1d;color:#fff;font-size:62px;font-weight:900;padding:6px 30px;border-radius:14px;border:5px solid #fff}}
.s{{position:absolute;left:44px;bottom:36px;font-size:44px;font-weight:800;color:#fff;text-shadow:3px 3px 0 #000,-3px 3px 0 #000,3px -3px 0 #000,-3px -3px 0 #000}}
.b{{position:absolute;left:44px;top:26px;background:#e11d1d;color:#fff;font-size:42px;font-weight:900;padding:5px 24px;border-radius:12px;border:4px solid #fff;font-family:'DejaVu Sans',sans-serif}}
</style><body><div class="bg"></div><div class="fade"></div><div class="k"></div><div class="b">TNPSC</div>
<div class="t1">கிரேன்</div><div class="t2">இல்லாமல்?</div><div class="h">216 அடி கோபுரம்!</div><div class="s">{SUB}</div></body></html>"""
if NAME == "tn3":
    HTML = HTML5
HTML6 = f"""<html><style>
body{{margin:0;width:1280px;height:720px;position:relative;overflow:hidden;font-family:'Noto Sans Tamil',sans-serif;background:#000}}
.a{{position:absolute;left:0;top:0;width:1280px;height:430px;background:url({LEFT}) center/cover;filter:saturate(1.35) contrast(1.1);clip-path:polygon(0 0,100% 0,100% 62%,0 100%)}}
.c{{position:absolute;left:0;bottom:0;width:1280px;height:430px;background:url({RIGHT}) center/cover;filter:saturate(1.4) contrast(1.1);clip-path:polygon(0 38%,100% 0,100% 100%,0 100%)}}
.band{{position:absolute;left:-40px;right:-40px;top:268px;height:176px;background:#d91414;transform:rotate(-5deg);border-top:8px solid #fff;border-bottom:8px solid #fff;box-shadow:0 14px 40px rgba(0,0,0,.7)}}
.t{{position:absolute;left:0;right:0;top:282px;text-align:center;font-size:132px;font-weight:900;color:#ffe14a;line-height:1.15;transform:rotate(-5deg);
 text-shadow:6px 6px 0 #000,-6px 6px 0 #000,6px -6px 0 #000,-6px -6px 0 #000}}
.s{{position:absolute;left:0;right:0;bottom:20px;text-align:center;font-size:46px;font-weight:800;color:#fff;text-shadow:3px 3px 0 #000,-3px 3px 0 #000,3px -3px 0 #000,-3px -3px 0 #000}}
.b{{position:absolute;left:26px;top:22px;background:#e11d1d;color:#fff;font-size:42px;font-weight:900;padding:5px 24px;border-radius:12px;border:4px solid #fff;font-family:'DejaVu Sans',sans-serif}}
</style><body><div class="a"></div><div class="c"></div><div class="band"></div><div class="t">{BIG}</div><div class="b">TNPSC</div><div class="s">{SUB}</div></body></html>"""
if NAME == "tn4":
    HTML = HTML6
HTML7 = f"""<html><style>
body{{margin:0;width:1280px;height:720px;position:relative;overflow:hidden;font-family:'Noto Sans Tamil',sans-serif;background:#000}}
.bg{{position:absolute;inset:0;background:url({MID}) center/cover;filter:saturate(1.3) brightness(.75) contrast(1.15)}}
.fade{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.9) 0%,rgba(0,0,0,.6) 50%,rgba(0,0,0,0) 85%)}}
.t{{position:absolute;left:46px;font-size:104px;font-weight:900;line-height:1.2;white-space:nowrap;text-shadow:6px 6px 0 #000,-6px 6px 0 #000,6px -6px 0 #000,-6px -6px 0 #000}}
.row{{position:absolute;left:50px;bottom:78px;display:flex;gap:70px}}
.c{{width:190px;height:190px;border-radius:50%;border:9px solid #ffd21f;box-shadow:0 0 30px rgba(255,200,40,.6),8px 10px 0 rgba(0,0,0,.6);background-size:cover;background-position:center;position:relative}}
.c span{{position:absolute;left:50%;bottom:-20px;transform:translateX(-50%);background:#d91414;color:#fff;font-size:28px;font-weight:900;padding:2px 14px;border-radius:10px;border:3px solid #fff;white-space:nowrap}}
.b{{position:absolute;right:30px;top:24px;background:#e11d1d;color:#fff;font-size:42px;font-weight:900;padding:5px 24px;border-radius:12px;border:4px solid #fff;font-family:'DejaVu Sans',sans-serif}}
.s{{position:absolute;right:30px;top:210px;font-size:34px;font-weight:800;white-space:nowrap;color:#fff;text-shadow:3px 3px 0 #000,-3px 3px 0 #000,3px -3px 0 #000,-3px -3px 0 #000}}
</style><body><div class="bg"></div><div class="fade"></div><div class="b">TNPSC</div>
<div class="t" style="top:30px;color:#fff">மதுரையை</div><div class="t" style="top:150px;color:#fff">ஆண்ட</div><div class="t" style="top:270px;color:#ffd21f">சுல்தான்?</div>
<div class="row"><div class="c" style="background-image:url({LEFT})"><span>மதுரா விஜயம்</span></div><div class="c" style="background-image:url({MID})"><span>நாயக்கர்</span></div><div class="c" style="background-image:url({RIGHT})"><span>மராட்டியர்</span></div></div>
<div class="s">{SUB}</div></body></html>"""
if NAME == "tn5":
    HTML = HTML7
HTML8 = f"""<html><style>
body{{margin:0;width:1280px;height:720px;position:relative;overflow:hidden;font-family:'Noto Sans Tamil',sans-serif;background:radial-gradient(circle at 50% 60%,#5a0b0b,#150000)}}
.band{{position:absolute;left:0;right:0;top:0;height:150px;background:#d91414;border-bottom:7px solid #fff}}
.t{{position:absolute;left:0;right:0;top:6px;text-align:center;font-size:96px;font-weight:900;line-height:1.35;white-space:nowrap;color:#fff;text-shadow:6px 6px 0 #000,-6px 6px 0 #000,6px -6px 0 #000,-6px -6px 0 #000}}
.f{{position:absolute;top:190px;width:500px;height:340px;border:9px solid #fff;background-size:cover;background-position:center;box-shadow:10px 12px 0 rgba(0,0,0,.65)}}
.f span,.k span{{position:absolute;left:0;right:0;bottom:0;background:#d91414;color:#fff;font-size:30px;font-weight:900;text-align:center;white-space:nowrap;padding:2px 0}}
.k{{position:absolute;left:520px;top:340px;width:230px;height:230px;border-radius:50%;border:10px solid #ffd21f;box-shadow:0 0 34px rgba(255,200,40,.7),8px 10px 0 rgba(0,0,0,.65);background-size:cover;background-position:center;overflow:hidden}}
.k span{{font-size:26px}}
.b{{position:absolute;left:24px;bottom:22px;background:#111;color:#ffd21f;font-size:36px;font-weight:900;padding:4px 18px;border-radius:12px;border:4px solid #ffd21f;font-family:'DejaVu Sans',sans-serif}}
.s{{position:absolute;left:0;right:0;bottom:16px;text-align:center;font-size:40px;font-weight:800;white-space:nowrap;color:#fff;text-shadow:3px 3px 0 #000,-3px 3px 0 #000,3px -3px 0 #000,-3px -3px 0 #000}}
</style><body><div class="band"></div><div class="t">{BIG}</div><div class="b">TNPSC</div>
<div class="f" style="left:50px;transform:rotate(-3deg);background-image:url({LEFT})"><span>வேலு நாச்சியார்</span></div>
<div class="f" style="right:50px;transform:rotate(3deg);background-image:url({MID})"><span>கட்டபொம்மன்</span></div>
<div class="k" style="background-image:url({RIGHT})"><span>வ.உ.சி</span></div>
<div class="s">{SUB}</div></body></html>"""
if NAME == "tn6":
    HTML = HTML8
HTML9 = f"""<html><style>
body{{margin:0;width:1280px;height:720px;position:relative;overflow:hidden;font-family:'Noto Sans Tamil',sans-serif;background:linear-gradient(135deg,#071a45,#0d2f7a 55%,#071a45)}}
.p{{position:absolute;left:36px;top:60px;width:560px;height:560px;border:10px solid #ffd21f;background-size:cover;background-position:center;transform:rotate(-2deg);box-shadow:12px 14px 0 rgba(0,0,0,.6)}}
.l{{position:absolute;left:36px;top:60px;width:560px;height:560px;transform:rotate(-2deg);display:flex;align-items:flex-end}}
.l span{{width:100%;background:#d91414;color:#fff;font-size:34px;font-weight:900;text-align:center;white-space:nowrap;padding:2px 0;margin:10px}}
.t{{position:absolute;left:640px;font-size:104px;font-weight:900;line-height:1.3;white-space:nowrap;color:#fff;text-shadow:6px 6px 0 #000,-6px 6px 0 #000,6px -6px 0 #000,-6px -6px 0 #000}}
.r{{position:absolute;left:790px;top:445px;width:210px;height:210px;border-radius:50%;border:10px solid #fff;background-size:cover;background-position:center;box-shadow:8px 10px 0 rgba(0,0,0,.6)}}
.n{{position:absolute;left:765px;top:600px;width:260px;text-align:center;font-size:27px;font-weight:900;white-space:nowrap;color:#fff;background:#d91414;border-radius:8px;padding:2px 0}}
.b{{position:absolute;right:26px;top:22px;background:#111;color:#ffd21f;font-size:34px;font-weight:900;padding:4px 16px;border-radius:12px;border:4px solid #ffd21f;font-family:'DejaVu Sans',sans-serif}}
.s{{position:absolute;left:620px;right:10px;bottom:12px;text-align:center;font-size:28px;font-weight:800;white-space:nowrap;color:#fff;text-shadow:3px 3px 0 #000,-3px 3px 0 #000,3px -3px 0 #000,-3px -3px 0 #000}}
</style><body>
<div class="p" style="background-image:url({LEFT})"></div><div class="l"><span>அம்பேத்கர் தலைமையில்</span></div>
<div class="t" style="top:60px">உலகின்</div><div class="t" style="top:180px">நீளமான</div><div class="t" style="top:300px;color:#ffd21f">புத்தகம்!</div>
<div class="r" style="background-image:url({MID})"></div><div class="n">கையால் எழுதியது</div><div class="b">TNPSC</div>
<div class="s">{SUB}</div></body></html>"""
HTML10 = f"""<html><style>
body{{margin:0;width:1280px;height:720px;position:relative;overflow:hidden;font-family:'Noto Sans Tamil',sans-serif;background:#0a1a40}}
.bg{{position:absolute;left:0;top:0;width:1280px;height:720px;background-size:cover;background-position:center;filter:saturate(1.25) contrast(1.08)}}
.sh{{position:absolute;left:0;top:0;width:1280px;height:720px;background:linear-gradient(90deg,rgba(6,16,48,.96) 0%,rgba(6,16,48,.88) 38%,rgba(6,16,48,0) 72%)}}
.t{{position:absolute;left:44px;font-weight:900;white-space:nowrap;line-height:1.15;text-shadow:6px 6px 0 #000,-6px 6px 0 #000,6px -6px 0 #000,-6px -6px 0 #000}}
.k{{position:absolute;left:46px;top:400px;background:#ffd21f;color:#0a1a40;font-size:132px;font-weight:900;padding:0 34px;border-radius:22px;border:8px solid #fff;
 transform:rotate(-4deg);font-family:'DejaVu Sans',sans-serif;white-space:nowrap;box-shadow:10px 12px 0 rgba(0,0,0,.6)}}
.r{{position:absolute;right:46px;top:34px;width:230px;height:230px;border-radius:50%;border:10px solid #fff;background-size:cover;background-position:center;box-shadow:8px 10px 0 rgba(0,0,0,.6)}}
.n{{position:absolute;right:46px;top:268px;width:230px;text-align:center;font-size:24px;font-weight:900;white-space:nowrap;color:#fff;background:#d91414;border-radius:8px;padding:2px 0}}
.b{{position:absolute;left:44px;top:26px;background:#111;color:#ffd21f;font-size:34px;font-weight:900;padding:4px 16px;border-radius:12px;border:4px solid #ffd21f;font-family:'DejaVu Sans',sans-serif}}
.s{{position:absolute;left:44px;bottom:18px;font-size:30px;font-weight:800;white-space:nowrap;color:#fff;text-shadow:3px 3px 0 #000,-3px 3px 0 #000,3px -3px 0 #000,-3px -3px 0 #000}}
</style><body>
<div class="bg" style="background-image:url({RIGHT})"></div><div class="sh"></div>
<div class="b">TNPSC</div>
<div class="t" style="top:92px;font-size:104px;color:#fff">ஒரே ஒரு</div><div class="t" style="top:214px;font-size:150px;color:#ffd21f">ஓட்டு!</div>
<div class="k">7 – 6</div>
<div class="r" style="background-image:url({MID})"></div><div class="n">கேசவானந்த பாரதி</div>
<div class="s">{SUB}</div></body></html>"""
HTML11 = f"""<html><style>
body{{margin:0;width:1280px;height:720px;position:relative;overflow:hidden;font-family:'Noto Sans Tamil',sans-serif;background:#140a0a}}
.p{{position:absolute;left:0;top:0;width:700px;height:590px;background-size:cover;background-position:center;filter:saturate(1.2) contrast(1.1)}}
.q{{position:absolute;left:712px;top:0;width:568px;height:290px;background-size:cover;background-position:center;filter:saturate(1.25)}}
.v{{position:absolute;left:712px;top:300px;width:568px;height:290px;background-size:cover;background-position:center;filter:saturate(1.2)}}
.st{{position:absolute;left:36px;top:300px;background:rgba(200,12,12,.92);color:#fff;font-size:92px;font-weight:900;padding:0 28px;border:8px solid #fff;border-radius:14px;
 transform:rotate(-8deg);white-space:nowrap;box-shadow:8px 10px 0 rgba(0,0,0,.6)}}
.ql{{position:absolute;left:726px;top:236px;background:#ffd21f;color:#111;font-size:34px;font-weight:900;padding:0 16px;border-radius:8px;white-space:nowrap}}
.vl{{position:absolute;left:726px;top:536px;background:#fff;color:#111;font-size:34px;font-weight:900;padding:0 16px;border-radius:8px;white-space:nowrap}}
.h{{position:absolute;left:0;top:590px;width:1280px;height:130px;background:#ffd21f}}
.t{{position:absolute;left:0;top:590px;width:1280px;text-align:center;font-size:84px;font-weight:900;color:#111;white-space:nowrap;line-height:1.15}}
.s{{position:absolute;left:0;top:684px;width:1280px;text-align:center;font-size:30px;font-weight:800;white-space:nowrap;color:#111}}
.b{{position:absolute;left:22px;top:20px;background:#111;color:#ffd21f;font-size:34px;font-weight:900;padding:4px 16px;border-radius:12px;border:4px solid #ffd21f;font-family:'DejaVu Sans',sans-serif}}
</style><body>
<div class="p" style="background-image:url({LEFT})"></div><div class="q" style="background-image:url({RIGHT})"></div><div class="v" style="background-image:url({MID})"></div>
<div class="b">TNPSC</div><div class="st">பறிமுதல்!</div><div class="ql">தங்க முக்கோணம்</div><div class="vl">1978 தீர்ப்பு</div>
<div class="h"></div><div class="t">காரணமே இல்லை?</div><div class="s">{SUB}</div></body></html>"""
if NAME == "con2":
    HTML = HTML10
HTML12 = f"""<html><style>
body{{margin:0;width:1280px;height:720px;position:relative;overflow:hidden;font-family:'Noto Sans Tamil',sans-serif;background:#0a1a40}}
.p{{position:absolute;left:0;top:0;width:1280px;height:600px;background-size:cover;background-position:center}}
.h{{position:absolute;left:0;top:600px;width:1280px;height:120px;background:#ffd21f}}
.t{{position:absolute;left:0;top:598px;width:1280px;text-align:center;font-size:66px;font-weight:900;color:#111;white-space:nowrap}}
.s{{position:absolute;left:0;top:676px;width:1280px;text-align:center;font-size:28px;font-weight:800;color:#111;white-space:nowrap}}
.b{{position:absolute;left:22px;top:20px;background:#111;color:#ffd21f;font-size:34px;font-weight:900;padding:4px 16px;border-radius:12px;border:4px solid #ffd21f;font-family:'DejaVu Sans',sans-serif}}
</style><body><div class="p" style="background-image:url({MID})"></div><div class="b">TNPSC</div><div class="h"></div><div class="t">{BIG}</div><div class="s">{SUB}</div></body></html>"""
if NAME == "con3":
    HTML = HTML11
if NAME in ("con4", "con5", "nm1", "nm2", "nm5", "nm6") or DAILY:
    HTML = HTML12
if NAME == "con1":
    HTML = HTML9
if NAME == "tn2":
    HTML = HTML4
if NAME == "tn1":
    HTML = HTML3
if NAME == "delhi4":   # part 4 uses a different thumbnail layout (full picture, big year, round inset) so the channel does not look like one template
    HTML = HTML2
thumb = OUT / "thumb.jpg"
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1280, "height": 720})
    pg.set_content(HTML)
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(thumb), type="jpeg", quality=92)
    b.close()
if Path(f"tools/story/{NAME}_thumb.jpg").exists():   # the picture the owner made in ChatGPT, Tamil text already in it
    import shutil
    shutil.copy(f"tools/story/{NAME}_thumb.jpg", str(thumb))
P.log(f"thumbnail ready: {thumb.stat().st_size // 1024} KB")

TITLE1 = "அடிமையாக விற்கப்பட்டவன் டெல்லியின் அரசனான கதை! | டெல்லி சுல்தானியம் பகுதி 1 | TNPSC"
DESC1 = """சந்தையில் அடிமையாக விற்கப்பட்ட சிறுவன் ஒரு நாள் டெல்லியின் அரசனானான். அவனுக்குப் பிறகு அரியணையில் அமர்ந்த இருவரும் அடிமைகள். அவர்களுக்கு நடுவில் ஒரு பெண்ணும்!

டெல்லி சுல்தானியத்தின் முதல் அத்தியாயமான அடிமை (மம்லுக்) வம்சத்தின் முழுக் கதை, 6 நிமிடத்தில்:
• குத்புதீன் ஐபக் - அடிமையிலிருந்து அரசன், லாக் பக்ஷ், குதுப் மினார்
• இல்துமிஷ் - டங்கா, ஜிட்டால், இக்தா முறை, நாற்பதின்மர் குழு
• ரசியா சுல்தானா - டெல்லியின் முதல் மற்றும் ஒரே பெண் ஆட்சியாளர்
• பால்பன் - இரத்தமும் இரும்பும், சிஜ்தா, பைபோஸ்

எல்லோரும் ரசிக்கக்கூடிய கதை. TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது. வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

அடுத்த பகுதி: அலாவுதீன் கில்ஜி, தன் மாமனாரைக் கொன்று அரசனானவன், மதுரை வரை படை அனுப்பியவன். தவறவிடாமல் இருக்க TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

உங்கள் கருத்து: இந்த நான்கு ஆட்சியாளர்களில் உங்களுக்கு மிகவும் பிடித்தவர் யார்? கீழே கமெண்டில் சொல்லுங்கள்!

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. வரலாற்றுத் தகவல்கள் பொதுவான பாடநூல் அறிவின்படி எழுதப்பட்டவை; தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலுடன் ஒப்பிட்டுப் பார்க்கவும்.

#TNPSC #DelhiSultanate #டெல்லிசுல்தானியம் #TNPSCHistory #ரசியாசுல்தானா #குதுப்மினார் #TamilHistory #TNPSCBites"""
TAGS1 = ["TNPSC", "Delhi Sultanate", "டெல்லி சுல்தானியம்", "குத்புதீன் ஐபக்", "இல்துமிஷ்", "ரசியா சுல்தானா", "பால்பன்",
        "குதுப் மினார்", "TNPSC history", "Mamluk dynasty", "அடிமை வம்சம்", "Tamil history story", "TNPSC Group 4", "TNPSC Bites"]


TITLE2 = "மாமனாரையே கொன்று அரசனானவன்! மதுரை வரை வந்த படை | டெல்லி சுல்தானியம் பகுதி 2 | TNPSC"
DESC2 = """தன்னை நம்பிய மாமனாரையே கொன்றான். அந்தக் கறையோடு டெல்லி அரியணையில் அமர்ந்தான். ஆனால் அதே மனிதன் மங்கோலியர்களை விரட்டினான், சந்தையில் விலையை நிர்ணயித்தான், அவனுடைய படை தமிழ்நாட்டின் மதுரை வரை வந்தது. அவன் வீரனா, வில்லனா?

டெல்லி சுல்தானியத்தின் இரண்டாம் அத்தியாயமான கில்ஜி வம்சத்தின் முழுக் கதை, 6 நிமிடத்தில்:
• ஜலாலுதீன் கில்ஜி - 1290, கில்ஜி வம்சத்தின் தொடக்கம்
• அலாவுதீன் கில்ஜி - காரா துரோகம், மங்கோலியர் தோல்வி, சந்தைச் சீர்திருத்தம், தாக், சேரா
• மாலிக் கபூர் - தேவகிரி, வாரங்கல், துவாரசமுத்திரம், மதுரை (1311)
• அலாய் தர்வாசா, சிரி கோட்டை, அமீர் குஸ்ரு

எல்லோரும் ரசிக்கக்கூடிய கதை. TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது. வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

முந்தைய பகுதி: அடிமை வம்சம் (பகுதி 1). அடுத்த பகுதி: தலைநகரையே தூக்கிக்கொண்டு போன அரசன். தவறவிடாமல் இருக்க TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

உங்கள் கருத்து: அலாவுதீன் வீரனா, வில்லனா? கீழே கமெண்டில் சொல்லுங்கள்!

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. வரலாற்றுத் தகவல்கள் பொதுவான பாடநூல் அறிவின்படி எழுதப்பட்டவை; தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலுடன் ஒப்பிட்டுப் பார்க்கவும்.

#TNPSC #DelhiSultanate #டெல்லிசுல்தானியம் #KhaljiDynasty #அலாவுதீன்கில்ஜி #மாலிக்கபூர் #TNPSCHistory #TamilHistory #TNPSCBites"""
TAGS2 = ["TNPSC", "Delhi Sultanate", "டெல்லி சுல்தானியம்", "கில்ஜி வம்சம்", "அலாவுதீன் கில்ஜி", "ஜலாலுதீன் கில்ஜி", "மாலிக் கபூர்",
         "Khalji dynasty", "Alauddin Khalji", "TNPSC history", "Tamil history story", "TNPSC Group 4", "TNPSC Bites"]
TITLE3 = "தலைநகரையே தூக்கிச் சென்ற அரசன்! மேதையா? முட்டாளா? | டெல்லி சுல்தானியம் பகுதி 3 | TNPSC"
DESC3 = """பெரிய அறிவாளி. ஆனால் வரலாறு அவனை முட்டாள் என்கிறது. தலைநகரையே ஆயிரம் கிலோமீட்டர் தூரத்துக்குத் தூக்கிச் சென்றான். வெள்ளிக்குப் பதிலாக செம்பு நாணயம் வெளியிட்டான். அவன் காலத்தில்தான் தெற்கே மதுரை சுல்தானியம், விஜயநகரம், பாமனி அரசுகள் பிறந்தன. அவன் மேதையா? முட்டாளா?

டெல்லி சுல்தானியத்தின் மூன்றாம் அத்தியாயமான துக்ளக் வம்சத்தின் முழுக் கதை, 6 நிமிடத்தில்:
• கியாசுதீன் துக்ளக் - 1320, துக்ளகாபாத், மரக் கூடாரம் இடிந்து மரணம்
• முகமது பின் துக்ளக் - தோவாப் வரி 1326, தலைநகர் தௌலதாபாத் 1327, செப்பு நாணயம் 1329
• இபன் பதூதா 1333, மதுரை சுல்தானியம் 1334, விஜயநகரம் 1336, பாமனி 1347
• பிரோஸ் ஷா துக்ளக் - கால்வாய்கள், ஃபிரோசாபாத், திவான்-இ-கைராத்
• தைமூர் படையெடுப்பு 1398, வம்சத்தின் முடிவு 1413

எல்லோரும் ரசிக்கக்கூடிய கதை. TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது. வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

முந்தைய பகுதிகள்: அடிமை வம்சம் (பகுதி 1), கில்ஜி வம்சம் (பகுதி 2). அடுத்த பகுதி: சையது, லோடி வம்சங்கள், பாபர். தவறவிடாமல் இருக்க TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

உங்கள் கருத்து: முகமது பின் துக்ளக் மேதையா? முட்டாளா? கீழே கமெண்டில் சொல்லுங்கள்!

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. வரலாற்றுத் தகவல்கள் பொதுவான பாடநூல் அறிவின்படி எழுதப்பட்டவை; தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலுடன் ஒப்பிட்டுப் பார்க்கவும்.

#TNPSC #DelhiSultanate #டெல்லிசுல்தானியம் #TughlaqDynasty #முகமதுபின்துக்ளக் #இபன்பதூதா #TNPSCHistory #TamilHistory #TNPSCBites"""
TAGS3 = ["TNPSC", "Delhi Sultanate", "டெல்லி சுல்தானியம்", "துக்ளக் வம்சம்", "முகமது பின் துக்ளக்", "பிரோஸ் ஷா துக்ளக்", "இபன் பதூதா",
         "Tughlaq dynasty", "Muhammad bin Tughluq", "TNPSC history", "Tamil history story", "TNPSC Group 4", "TNPSC Bites"]
TITLE4 = "ஒரே நாளில் முடிந்த சுல்தானியம்! பானிப்பட் 1526 | டெல்லி சுல்தானியம் பகுதி 4 | TNPSC"
DESC4 = """320 ஆண்டுகள் இந்தியாவை ஆண்ட டெல்லி சுல்தானியம், 1526 ஏப்ரல் 21-ஆம் தேதி ஒரே போரில் முடிவுக்கு வந்தது. ஒரு லட்சம் வீரர்களும் நூற்றுக்கணக்கான யானைகளும் இருந்தும், ஏன் இப்ராகிம் லோடி தோற்றான்? வெறும் 12 ஆயிரம் வீரர்களோடு வந்த பாபர் எப்படி வென்றான்?

டெல்லி சுல்தானியத்தின் நான்காம் மற்றும் கடைசி அத்தியாயம், சுமார் 5 நிமிடத்தில்:
• சையது வம்சம் - கிசர் கான் 1414, சோம்பேறி அரசன் ஆலம் ஷா, "டெல்லியிலிருந்து பாலம் வரை" பழமொழி
• லோடி வம்சம் - பகலோல் லோடி 1451, சிக்கந்தர் லோடி, ஆக்ரா நகரம் 1504, கஸ்-இ-சிக்கந்தரி
• இப்ராகிம் லோடி - தௌலத் கான் லோடி பாபரை அழைத்தது
• முதல் பானிப்பட் போர் 1526 - பீரங்கிகள், துப்பாக்கிகள், மிரண்ட யானைகள்

எல்லோரும் ரசிக்கக்கூடிய கதை. TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது. வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

முந்தைய பகுதிகள்: அடிமை வம்சம், கில்ஜி வம்சம், துக்ளக் வம்சம். அடுத்த தொடர்: தமிழ்நாட்டின் வரலாறு. தவறவிடாமல் இருக்க TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

உங்கள் கருத்து: டெல்லி சுல்தானியத்தின் ஐந்து வம்சங்களில் உங்களுக்குப் பிடித்தது எது? கீழே கமெண்டில் சொல்லுங்கள்!

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. வரலாற்றுத் தகவல்கள் பொதுவான பாடநூல் அறிவின்படி எழுதப்பட்டவை; தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலுடன் ஒப்பிட்டுப் பார்க்கவும்.

#TNPSC #DelhiSultanate #டெல்லிசுல்தானியம் #FirstBattleOfPanipat #பானிப்பட் #பாபர் #TNPSCHistory #TamilHistory #TNPSCBites"""
TAGS4 = ["TNPSC", "Delhi Sultanate", "டெல்லி சுல்தானியம்", "சையது வம்சம்", "லோடி வம்சம்", "இப்ராகிம் லோடி", "பாபர்",
         "முதல் பானிப்பட் போர்", "First Battle of Panipat", "Lodi dynasty", "TNPSC history", "Tamil history story", "TNPSC Group 4", "TNPSC Bites"]
TITLETN1 = "2000 வருஷம் முன் கட்டிய அணை, இன்றும் ஓடுது! | தமிழ்நாட்டு வரலாறு பகுதி 1 | TNPSC"
DESCTN1 = """தமிழ்நாட்டு வரலாறு, பகுதி 1: சங்க காலம். 2000 வருஷத்துக்கு முன் கரிகால சோழன் கட்டிய கல்லணை இன்றும் தண்ணீர் பாய்ச்சுகிறது. சேரர், சோழர், பாண்டியர் என்ற மூவேந்தர் யார்? சங்க காலத்தின் முழுக் கதை, சுமார் 5 நிமிடத்தில்.

இந்த வீடியோவில்:
• மூவேந்தர் அடையாளம் - வில், புலி, மீன்; பனம்பூ, ஆத்திப்பூ, வேப்பம்பூ
• சங்கம் மற்றும் சங்க நூல்கள் - தொல்காப்பியம், எட்டுத்தொகை, பத்துப்பாட்டு
• கரிகால சோழன் - வெண்ணிப் போர், கல்லணை, பூம்புகார்
• சிலப்பதிகாரம் - கண்ணகி, நெடுஞ்செழியன், செங்குட்டுவன்
• ரோமானிய வணிகம் - முசிறி, கொற்கை, பூம்புகார், அரிக்கமேடு

எல்லோரும் ரசிக்கக்கூடிய கதை. TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது. வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

அடுத்த பகுதி: களப்பிரர் மற்றும் பல்லவர். தவறவிடாமல் இருக்க TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

உங்கள் கருத்து: சேரன், சோழன், பாண்டியன் மூவரில் உங்களுக்குப் பிடித்தவர் யார்? கீழே கமெண்டில் சொல்லுங்கள்!

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. சங்க காலத்தின் ஆண்டுகள் வரலாற்றாசிரியர்களிடையே சற்று மாறுபடும். கண்ணகி கதை இலக்கிய மரபு. தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலுடன் ஒப்பிட்டுப் பார்க்கவும்.

#TNPSC #தமிழ்நாட்டுவரலாறு #சங்ககாலம் #கல்லணை #கரிகாலசோழன் #சிலப்பதிகாரம் #TNPSCHistory #TamilHistory #TNPSCBites"""
TAGSTN1 = ["TNPSC", "தமிழ்நாட்டு வரலாறு", "சங்க காலம்", "மூவேந்தர்", "கரிகால சோழன்", "கல்லணை", "சிலப்பதிகாரம்", "கண்ணகி",
           "Sangam age", "Tamil Nadu history", "Kallanai", "Karikala Chola", "TNPSC history", "Tamil history story", "TNPSC Group 4", "TNPSC Bites"]
TITLETN2 = "தமிழகத்தின் இருண்ட காலம் உண்மையா? களப்பிரர் முதல் பல்லவர் வரை | தமிழ்நாட்டு வரலாறு பகுதி 2 | TNPSC"
DESCTN2 = """தமிழ்நாட்டு வரலாறு, பகுதி 2: களப்பிரர் மற்றும் பல்லவர். தங்கள் கல்வெட்டுகளையே கிட்டத்தட்ட விட்டுவைக்காத ஒரு வம்சம் தமிழகத்தை ஆண்டது. அவர்களைப் பற்றி நமக்குத் தெரிந்தது எதிரிகள் எழுதியதுதான். இருண்ட காலம் என்று சொல்லப்படுவது உண்மையா? பிறகு வந்த பல்லவர் மாமல்லபுரத்தை எப்படிப் படைத்தார்கள்? சுமார் 4 நிமிடத்தில் முழுக் கதை.

இந்த வீடியோவில்:
• களப்பிரர் - வேள்விக்குடிச் செப்பேடு, இருண்ட காலம் உண்மையா?
• அந்தக் காலத்தின் நூல்கள் - பதினெண் கீழ்க்கணக்கு, புத்ததத்தர், வஜ்ரநந்தி
• பல்லவர் - சிம்மவிஷ்ணு, காஞ்சிபுரம்
• மகேந்திரவர்மன் - மத்தவிலாசப் பிரகசனம், குடைவரைக் கோயில், மண்டகப்பட்டுக் கல்வெட்டு
• நரசிம்மவர்மன் மாமல்லன் - வாதாபி வெற்றி 642, மாமல்லபுரம், பஞ்சரதம், கடற்கரைக் கோயில், யுனெஸ்கோ 1984

எல்லோரும் ரசிக்கக்கூடிய கதை. TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது. வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

முந்தைய பகுதி: சங்க காலம். அடுத்த பகுதி: சோழர்களின் எழுச்சி. தவறவிடாமல் இருக்க TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

உங்கள் கருத்து: மகாபலிபுரத்தை நேரில் பார்த்திருக்கிறீர்களா? கீழே கமெண்டில் சொல்லுங்கள்!

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. களப்பிரர் காலம், திருக்குறள் காலம் ஆகியவை வரலாற்றாசிரியர்களிடையே விவாதத்திற்கு உரியவை. தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலுடன் ஒப்பிட்டுப் பார்க்கவும்.

#TNPSC #தமிழ்நாட்டுவரலாறு #களப்பிரர் #பல்லவர் #மாமல்லபுரம் #TNPSCHistory #TamilHistory #TNPSCBites"""
TAGSTN2 = ["TNPSC", "தமிழ்நாட்டு வரலாறு", "களப்பிரர்", "பல்லவர்", "மகேந்திரவர்மன்", "நரசிம்மவர்மன்", "மாமல்லபுரம்", "இருண்ட காலம்",
           "Kalabhras", "Pallavas", "Mamallapuram", "Tamil Nadu history", "TNPSC history", "Tamil history story", "TNPSC Group 4", "TNPSC Bites"]
TITLETN3 = "ராஜராஜ சோழன் எப்படி அரசனானான்? பிற்காலச் சோழர் | தமிழ்நாட்டு வரலாறு பகுதி 3 | TNPSC"
DESCTN3 = """தமிழ்நாட்டு வரலாறு, பகுதி 3: பிற்காலச் சோழர்கள். 1,000 ஆண்டுகளுக்கு முன், கிரேன் இல்லாத காலத்தில் 216 அடி உயரக் கோபுரம் எப்படி எழுந்தது? காவிரிக் கரையில் ஒரு சின்ன அரசாக எழுந்த சோழர், இராஜராஜன் காலத்தில் எப்படிப் பேரரசானார்கள்? சுமார் 5 நிமிடத்தில் முழுக் கதை.

இந்த வீடியோவில்:
• விஜயாலயன், ஆதித்த சோழன் - திருப்புறம்பியம் போர், பல்லவர் முடிவு
• முதலாம் பராந்தகன் - மதுரை கொண்டான், தக்கோலம் போர் 949
• உத்தரமேரூர் கல்வெட்டு - குடவோலை முறைத் தேர்தல்
• ஆதித்த கரிகாலன் மர்மம், செம்பியன் மாதேவி
• இராஜராஜ சோழன் - நில அளவை, காந்தளூர்ச் சாலை, இலங்கை வெற்றி, தேவாரம் மீட்பு
• தஞ்சாவூர் பெரிய கோயில் - 1003 முதல் 1010, யுனெஸ்கோ 1987

TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது. வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

முந்தைய பகுதி: களப்பிரர், பல்லவர். அடுத்த பகுதி: இராஜேந்திர சோழன். தவறவிடாமல் இருக்க TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

உங்கள் கருத்து: தஞ்சாவூர் பெரிய கோயிலை நேரில் பார்த்திருக்கிறீர்களா? கீழே கமெண்டில் சொல்லுங்கள்!

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. சில தகவல்கள் (80 டன் கல், சாரப்பள்ளம், தேவாரம் மீட்புக் கதை) மரபுச் செய்திகள். தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலுடன் ஒப்பிட்டுப் பார்க்கவும்.

#TNPSC #தமிழ்நாட்டுவரலாறு #சோழர் #இராஜராஜசோழன் #தஞ்சைபெரியகோயில் #TNPSCHistory #TNPSCBites"""
TAGSTN3 = ["TNPSC", "தமிழ்நாட்டு வரலாறு", "சோழர்", "இராஜராஜ சோழன்", "தஞ்சை பெரிய கோயில்", "குடவோலை", "பொன்னியின் செல்வன்", "Cholas", "Rajaraja Chola", "Brihadisvara temple", "Tamil Nadu history", "TNPSC history", "Tamil history story", "TNPSC Group 4", "TNPSC Bites"]
TITLETN4 = "கங்கையையும் கடலையும் வென்ற மன்னன்! இராஜேந்திர சோழன் | தமிழ்நாட்டு வரலாறு பகுதி 4 | TNPSC"
DESCTN4 = """தமிழ்நாட்டு வரலாறு, பகுதி 4: இராஜேந்திர சோழன். தோற்ற அரசர்களின் தலையில் கங்கை நீர்க் குடங்களை சுமக்க வைத்த படை, கடல் கடந்து கடாரத்தை வென்ற கடற்படை. சுமார் 5 நிமிடத்தில் முழுக் கதை.

இந்த வீடியோவில்:
• இலங்கை முழுவதும் வெற்றி, ஐந்தாம் மகிந்தன் சிறை
• கங்கைப் படையெடுப்பு (சுமார் 1021): கலிங்கம், வங்காளம், மகிபாலன்
• கங்கைகொண்ட சோழபுரம், சோழ கங்கம் ஏரி, கங்கைகொண்ட சோழீஸ்வரம் (யுனெஸ்கோ 2004)
• கடாரப் படையெடுப்பு (சுமார் 1025): ஸ்ரீவிஜயம், 14 இடங்கள்
• சீனாவுக்குச் சோழர் தூதுக்குழு (1015)

TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது. வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

முந்தைய பகுதி: பிற்காலச் சோழர்கள். அடுத்த பகுதி: பாண்டியர், நாயக்கர், மராட்டியர். தவறவிடாமல் இருக்க TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

உங்கள் கருத்து: இராஜேந்திரனின் எந்த வெற்றி உங்களை மிகவும் வியக்க வைத்தது? கீழே கமெண்டில் சொல்லுங்கள்!

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. சில தகவல்கள் (கங்கை நீர்க் குடங்கள், சோழ கங்கம் ஏரி, ஸ்ரீவிஜயத் தடை) கல்வெட்டு மற்றும் மரபுச் செய்திகள். தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலுடன் ஒப்பிட்டுப் பார்க்கவும்.

#TNPSC #தமிழ்நாட்டுவரலாறு #இராஜேந்திரசோழன் #கங்கைகொண்டசோழபுரம் #கடாரம்கொண்டான் #TNPSCHistory #TNPSCBites"""
TAGSTN4 = ["TNPSC", "தமிழ்நாட்டு வரலாறு", "இராஜேந்திர சோழன்", "கங்கை கொண்ட சோழன்", "கடாரம் கொண்டான்", "கங்கைகொண்ட சோழபுரம்", "சோழர்", "Rajendra Chola", "Gangaikonda Cholapuram", "Chola navy", "Tamil Nadu history", "TNPSC history", "Tamil history story", "TNPSC Group 4", "TNPSC Bites"]
TITLETN5 = "மதுரையை ஆண்ட சுல்தான்கள்! பாண்டியர், நாயக்கர், மராட்டியர் | தமிழ்நாட்டு வரலாறு பகுதி 5 | TNPSC"
DESCTN5 = """தமிழ்நாட்டு வரலாறு, பகுதி 5: பாண்டியர், நாயக்கர், மராட்டியர். டெல்லி சுல்தானியத்திலிருந்து பிரிந்த மதுரை சுல்தானியம் எப்படி உருவானது? அதை ஒரு பெண் எழுதிய காவியம் எப்படிப் பதிவு செய்தது? சுமார் 5 நிமிடத்தில் முழுக் கதை.

இந்த வீடியோவில்:
• கொப்பம் போர் 1054, பாண்டியர் எழுச்சி, மார்கோ போலோ வருகை
• மாலிக் கபூர் தாக்குதல் 1311, மதுரை சுல்தானியம் 1334, இபின் பட்டூட்டா
• குமார கம்பணன் வெற்றி, கங்காதேவியின் மதுரா விஜயம்
• விஸ்வநாத நாயக்கர், பாளையக்காரர் முறை, தலைக்கோட்டைப் போர் 1565
• திருமலை நாயக்கர் அரண்மனை (1636), சரஸ்வதி மகால் நூலகம்
• தஞ்சை மராட்டியர்: ஏகோஜி 1674, செஞ்சிக் கோட்டை, இரண்டாம் சரபோஜி

TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது. வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

முந்தைய பகுதி: இராஜேந்திர சோழன். அடுத்த பகுதி: ஐரோப்பியர் முதல் சுதந்திரப் போராட்டம் வரை. தவறவிடாமல் இருக்க TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

உங்கள் கருத்து: திருமலை நாயக்கர் அரண்மனையை நேரில் பார்த்திருக்கிறீர்களா? கீழே கமெண்டில் சொல்லுங்கள்!

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. சில தகவல்கள் (இபின் பட்டூட்டா விவரிப்பு, ஐரோப்பியக் கட்டடக் கலைஞர் தாக்கம், பாளையக்காரர் முறையை உருவாக்கியவர், தடுப்பூசி ஊக்குவிப்பு) மரபுச் செய்திகள். தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலுடன் ஒப்பிட்டுப் பார்க்கவும்.

#TNPSC #தமிழ்நாட்டுவரலாறு #மதுரைசுல்தானியம் #நாயக்கர் #மராட்டியர் #TNPSCHistory #TNPSCBites"""
TAGSTN5 = ["TNPSC", "தமிழ்நாட்டு வரலாறு", "மதுரை சுல்தானியம்", "நாயக்கர்", "திருமலை நாயக்கர்", "தஞ்சை மராட்டியர்", "இரண்டாம் சரபோஜி", "Madurai Sultanate", "Nayaks of Madurai", "Thanjavur Marathas", "Tamil Nadu history", "TNPSC history", "Tamil history story", "TNPSC Group 4", "TNPSC Bites"]
TITLETN6 = "தூக்குமேடை வரை சென்ற வீரர்கள்! ஐரோப்பியர் முதல் சுதந்திரம் வரை | தமிழ்நாட்டு வரலாறு பகுதி 6 | TNPSC"
DESCTN6 = """தமிழ்நாட்டு வரலாறு, பகுதி 6 (இறுதி): ஐரோப்பியர் வருகை முதல் சுதந்திரப் போராட்டம் வரை. வேலு நாச்சியார், குயிலி, கட்டபொம்மன், மருது சகோதரர்கள், வ.உ.சி, பாரதியார் எனத் தூக்குமேடை வரை சென்ற வீரர்களின் முழுக் கதை, சுமார் 5 நிமிடத்தில்.

இந்த வீடியோவில்:
• போர்த்துகீசியர், டச்சு, டேனிஷ், ஆங்கிலேயர், பிரெஞ்சுக்காரர் வருகை (1522 முதல் 1674 வரை)
• கர்நாடகப் போர்கள் 1746-1763, ஆற்காடு 1751, வந்தவாசி 1760
• பூலித்தேவன், வேலு நாச்சியார் (1780), குயிலி, கட்டபொம்மன் (1799), மருது சகோதரர்கள் (1801)
• வேலூர் சிப்பாய் கிளர்ச்சி 1806
• வ.உ.சி, வாஞ்சிநாதன், ராஜாஜியின் உப்பு சத்தியாகிரகம், சுதந்திரம் 1947

TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது. வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

முந்தைய பகுதி: பாண்டியர், நாயக்கர், மராட்டியர். இது இந்தத் தொடரின் இறுதிப் பகுதி. தவறவிடாமல் இருக்க TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

உங்கள் கருத்து: உங்களுக்குப் பிடித்த தமிழ்நாட்டு விடுதலை வீரர் யார்? கீழே கமெண்டில் சொல்லுங்கள்!

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. சில தகவல்கள் (தமிழ் அச்சுப் பெருமை, வேலு நாச்சியார் மற்றும் குயிலி விவரங்கள், பூலித்தேவன் முதல் எதிர்ப்பு) மரபுச் செய்திகள். தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலையும் சரிபார்த்துக் கொள்ளுங்கள்.

#TNPSC #தமிழ்நாட்டுவரலாறு #கட்டபொம்மன் #வேலுநாச்சியார் #வஉசி #TNPSCHistory #TNPSCBites"""
TAGSTN6 = ["TNPSC", "தமிழ்நாட்டு வரலாறு", "கட்டபொம்மன்", "வேலு நாச்சியார்", "குயிலி", "வ.உ.சிதம்பரம் பிள்ளை", "மருது சகோதரர்கள்", "வேலூர் சிப்பாய் கிளர்ச்சி", "Kattabomman", "Velu Nachiyar", "VOC Chidambaram Pillai", "Tamil Nadu freedom struggle", "Tamil Nadu history", "TNPSC history", "TNPSC Group 4", "TNPSC Bites"]
TITLECON1 = "உலகின் மிக நீளமான புத்தகம்! இந்திய அரசியலமைப்பு உருவான கதை | பகுதி 1 | TNPSC"
DESCCON1 = """இந்திய அரசியலமைப்பு உருவான கதை, பகுதி 1: அரசியல் நிர்ணய சபை முதல் 1950 ஜனவரி 26 வரை. 2 ஆண்டு 11 மாதம் 18 நாள் எடுத்து எழுதிய உலகின் மிக நீளமான எழுதப்பட்ட அரசியலமைப்பின் கதை, சுமார் 5 நிமிடத்தில்.

இந்த வீடியோவில்:
• கேபினட் மிஷன் 1946, அரசியல் நிர்ணய சபையின் முதல் கூட்டம் (9.12.1946)
• வரைவுக்குழு (29.8.1947), தலைவர் அம்பேத்கர், சென்னை மாகாணத்தின் மூன்று உறுப்பினர்கள்
• ஏற்பு 26.11.1949, நடைமுறை 26.1.1950, ஏன் அந்த நாள்?
• கையால் எழுதிய அசல் அரசியலமைப்பு: பிரேம் பிஹாரி நாராயண் ரைசாடா, நந்தலால் போஸ்
• சம்பகம் துரைராஜன் வழக்கு 1951, முதல் அரசியலமைப்புத் திருத்தம், சரி 15(4)

TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது. வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

இது 5 பகுதித் தொடர். அடுத்த பகுதி: முகவுரை மற்றும் அடிப்படை உரிமைகள். தவறவிடாமல் இருக்க TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

உங்கள் கருத்து: அரசியலமைப்பில் உங்களுக்குப் பிடித்த சரி எது? கீழே கமெண்டில் சொல்லுங்கள்!

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. படங்கள் கற்பனை ஓவியங்கள், உண்மையான முகங்கள் அல்ல. தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலையும் சரிபார்த்துக் கொள்ளுங்கள்.

#TNPSC #இந்தியஅரசியலமைப்பு #TNPSCPolity #அம்பேத்கர் #IndianConstitution #TNPSCBites"""
TAGSCON1 = ["TNPSC", "இந்திய அரசியலமைப்பு", "அரசியல் நிர்ணய சபை", "அம்பேத்கர்", "சம்பகம் துரைராஜன் வழக்கு", "அரசியலமைப்பு தினம்", "Indian Constitution", "Constituent Assembly", "Ambedkar", "TNPSC Polity", "Indian Polity in Tamil", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Bites"]
TITLECON2 = "ஒரே ஒரு ஓட்டில் காப்பாற்றப்பட்ட அரசியலமைப்பு! முகவுரையின் கதை | பகுதி 2 | TNPSC"
DESCCON2 = """இந்திய அரசியலமைப்பு உருவான கதை, பகுதி 2: முகவுரை. "நாங்கள், இந்திய மக்கள்" என்று தொடங்கும் முகவுரையின் கதை, 7க்கு 6 என்ற ஒரே ஒரு ஓட்டு வித்தியாசத்தில் வந்த கேசவானந்த பாரதி தீர்ப்புடன், சுமார் 5 நிமிடத்தில்.

இந்த வீடியோவில்:
• குறிக்கோள் தீர்மானம் (நேரு): 13.12.1946 முன்வைப்பு, 22.1.1947 ஏற்பு
• முகவுரையின் 5 சொற்கள்: இறையாண்மை, சமதர்மம், மதச்சார்பின்மை, மக்களாட்சி, குடியரசு
• 42-வது திருத்தம் 1976, எஸ்.ஆர். பொம்மை வழக்கு (1994)
• பெருபாரி வழக்கு (1960): முகவுரை அரசியலமைப்பின் பகுதி இல்லை
• கேசவானந்த பாரதி வழக்கு (24.4.1973): 13 நீதிபதிகள், 7-6, அடிப்படைக் கட்டமைப்புக் கொள்கை

TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது. வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

இது 5 பகுதித் தொடர். முந்தைய பகுதி: உலகின் மிக நீளமான புத்தகம் (பகுதி 1). அடுத்த பகுதி: அடிப்படை உரிமைகள் மற்றும் மேனகா காந்தி வழக்கு. தவறவிடாமல் இருக்க TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

உங்கள் கருத்து: முகவுரையின் எந்தச் சொல் உங்களுக்கு மிகவும் பிடிக்கும்? கீழே கமெண்டில் சொல்லுங்கள்!

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. படங்கள் கற்பனை ஓவியங்கள், உண்மையான முகங்கள் அல்ல. தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலையும் சரிபார்த்துக் கொள்ளுங்கள்.

#TNPSC #இந்தியஅரசியலமைப்பு #முகவுரை #கேசவானந்தபாரதி #IndianConstitution #TNPSCBites"""
TAGSCON2 = ["TNPSC", "இந்திய அரசியலமைப்பு", "முகவுரை", "கேசவானந்த பாரதி வழக்கு", "அடிப்படைக் கட்டமைப்பு", "பெருபாரி வழக்கு", "42வது திருத்தம்", "Preamble of Indian Constitution", "Kesavananda Bharati case", "Basic structure doctrine", "TNPSC Polity", "Indian Polity in Tamil", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Bites"]
TITLECON3 = "பாஸ்போர்ட்டைப் பறித்த அரசு! உரிமைகளையே மாற்றிய மேனகா காந்தி வழக்கு | பகுதி 3 | TNPSC"
DESCCON3 = """இந்திய அரசியலமைப்பு உருவான கதை, பகுதி 3: அடிப்படை உரிமைகள். 1977-ல் மேனகா காந்தியின் பாஸ்போர்ட்டைக் காரணமே சொல்லாமல் அரசு பறிமுதல் செய்தது. அந்த வழக்கு சரத்து 21-க்கே புது அர்த்தம் தந்த கதை, சுமார் 6 நிமிடத்தில்.

இந்த வீடியோவில்:
• அடிப்படை உரிமைகள்: பகுதி III, சரத்து 12–35, ஆறு உரிமைகள்
• நேரு அறிக்கை 1928, ஜே.பி. கிருபளானி உப குழு
• பிஜோ இம்மானுவேல் வழக்கு (1986): தேசிய கீதம் பாட மறுத்த குழந்தைகள்
• சொத்துரிமை நீக்கம்: 44-வது திருத்தம் 1978, சரத்து 300A
• ஏ.கே. கோபாலன் (1950) மற்றும் மேனகா காந்தி (25.1.1978): தங்க முக்கோணம் சரத்து 14, 19, 21
• புட்டசாமி வழக்கு (24.8.2017): தனிமை உரிமை; சரத்து 21A (2002); சரத்து 32

TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது. வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

இது 5 பகுதித் தொடர். முந்தைய பகுதி: முகவுரையின் கதை (பகுதி 2). அடுத்த பகுதி: வழிகாட்டு நெறிகளும் அடிப்படைக் கடமைகளும். தவறவிடாமல் இருக்க TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

உங்கள் கருத்து: எந்த அடிப்படை உரிமை உங்களுக்கு மிக முக்கியம்? கீழே கமெண்டில் சொல்லுங்கள்!

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. படங்கள் கற்பனை ஓவியங்கள், உண்மையான முகங்கள் அல்ல. தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலையும் சரிபார்த்துக் கொள்ளுங்கள்.

#TNPSC #இந்தியஅரசியலமைப்பு #அடிப்படைஉரிமைகள் #மேனகாகாந்திவழக்கு #IndianConstitution #TNPSCBites"""
TAGSCON3 = ["TNPSC", "இந்திய அரசியலமைப்பு", "அடிப்படை உரிமைகள்", "மேனகா காந்தி வழக்கு", "சரத்து 21", "தங்க முக்கோணம்", "புட்டசாமி வழக்கு", "Fundamental Rights", "Maneka Gandhi case", "Article 21", "Golden triangle", "TNPSC Polity", "Indian Polity in Tamil", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Bites"]
TITLECON4 = "கோர்ட்டில் கேட்க முடியாத சட்டம்! வழிகாட்டு நெறிகளும் கடமைகளும் | பகுதி 4 | TNPSC"
DESCCON4 = """இந்திய அரசியலமைப்பு உருவான கதை, பகுதி 4: வழிகாட்டு நெறிகளும் அடிப்படைக் கடமைகளும். 179 ரூபாய் 20 பைசா ஜீவனாம்சத்துக்காக நடந்த ஷா பானோ வழக்கில் தொடங்கி, நீதிமன்றத்தில் கேட்க முடியாத சட்டங்களின் கதை, சுமார் 6 நிமிடத்தில்.

இந்த வீடியோவில்:
• வழிகாட்டு நெறிகள்: பகுதி IV, சரத்து 36–51; சரத்து 37; சம்பகம் வழக்கு (1951)
• ஹுசைனாரா காத்துன் வழக்கு (1979): சரத்து 39A, விரைவான விசாரணை
• சரத்து 45: 1950-ல் 10 ஆண்டுக் காலக்கெடு, 2002-ல் சரத்து 21A (86-வது திருத்தம்)
• சரத்து 40: பஞ்சாயத்து, 73-வது திருத்தம் 1992
• ஷா பானோ வழக்கு (23.4.1985) மற்றும் சரத்து 44: பொது சிவில் சட்டம்
• மினர்வா மில்ஸ் வழக்கு (1980): உரிமை-நெறி இணக்கம், அடிப்படைக் கட்டமைப்பு
• அடிப்படைக் கடமைகள்: 42-வது திருத்தம் 1976, சரத்து 51A, 11 கடமைகள்

TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது. வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

இது 5 பகுதித் தொடர். முந்தைய பகுதி: அடிப்படை உரிமைகள் (பகுதி 3). அடுத்த பகுதி: நாடாளுமன்றம், குடியரசுத் தலைவர், நீதித்துறை. தவறவிடாமல் இருக்க TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

உங்கள் கருத்து: பொது சிவில் சட்டம் பற்றி உங்கள் கருத்து என்ன? கீழே கமெண்டில் சொல்லுங்கள்!

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. படங்கள் கற்பனை ஓவியங்கள், உண்மையான முகங்கள் அல்ல. தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலையும் சரிபார்த்துக் கொள்ளுங்கள்.

#TNPSC #இந்தியஅரசியலமைப்பு #வழிகாட்டுநெறிகள் #அடிப்படைக்கடமைகள் #IndianConstitution #TNPSCBites"""
TAGSCON4 = ["TNPSC", "இந்திய அரசியலமைப்பு", "வழிகாட்டு நெறிகள்", "அடிப்படைக் கடமைகள்", "ஷா பானோ வழக்கு", "மினர்வா மில்ஸ் வழக்கு", "சரத்து 51A", "Directive Principles", "Fundamental Duties", "Shah Bano case", "Minerva Mills case", "TNPSC Polity", "Indian Polity in Tamil", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Bites"]
TITLECON5 = "ஒரு துறவி, ஒரு பிரதமர், 13 நீதிபதிகள்! அரசியலமைப்பைக் காத்த வழக்கு | பகுதி 5 | TNPSC"
DESCCON5 = """இந்திய அரசியலமைப்பு உருவான கதை, இறுதிப் பகுதி 5: நாடாளுமன்றம், குடியரசுத் தலைவர், நீதித்துறை. ஒரு துறவியின் வழக்கு எப்படி நம் அரசியலமைப்பைக் காத்தது என்ற கதை, சுமார் 6 நிமிடத்தில்.

இந்த வீடியோவில்:
• கேசவானந்த பாரதி வழக்கு (1973): 13 நீதிபதிகள், 7-6, அடிப்படைக் கட்டமைப்புக் கோட்பாடு, சரத்து 368
• இந்திரா காந்தி - ராஜ் நாராயண் வழக்கு: அலகாபாத் தீர்ப்பு 12.6.1975, நெருக்கடி நிலை
• குடியரசுத் தலைவர்: சரத்து 74, சரத்து 123 அவசரச் சட்டம், பாக்கெட் வீட்டோ
• எஸ்.ஆர். போம்மை வழக்கு (1994): சரத்து 356, பெரும்பான்மையை நிரூபிக்கும் இடம் சட்டசபை
• சரத்து 32, சரத்து 226: நீதிமன்றங்களின் அதிகாரம்

TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது. வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

இது 5 பகுதித் தொடரின் இறுதிப் பகுதி. முந்தைய பகுதிகள்: பகுதி 4 வழிகாட்டு நெறிகள் https://youtube.com/watch?v=Q0zyNHulwLQ ; பகுதி 3 அடிப்படை உரிமைகள் https://youtube.com/watch?v=e6P6hrwDB90 . TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

உங்கள் கருத்து: நாடாளுமன்றம் அரசியலமைப்பை எவ்வளவு வரை மாற்றலாம்? கீழே கமெண்டில் சொல்லுங்கள்!

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. படங்கள் கற்பனை ஓவியங்கள், உண்மையான முகங்கள் அல்ல. தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலையும் சரிபார்த்துக் கொள்ளுங்கள்.

#TNPSC #இந்தியஅரசியலமைப்பு #கேசவானந்தாவழக்கு #அடிப்படைக்கட்டமைப்பு #IndianConstitution #TNPSCBites"""
TAGSCON5 = ["TNPSC", "இந்திய அரசியலமைப்பு", "கேசவானந்த பாரதி வழக்கு", "அடிப்படைக் கட்டமைப்பு", "போம்மை வழக்கு", "சரத்து 356", "குடியரசுத் தலைவர்", "Kesavananda Bharati case", "Basic Structure doctrine", "Bommai case", "Article 356", "TNPSC Polity", "Indian Polity in Tamil", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Bites"]
TITLENM1 = "தலைப்பாகைக்காக நடந்த புரட்சி! வேலூர் கலகம் 1806 | தேசிய இயக்கம் பகுதி 1 | TNPSC"
DESCNM1 = """இந்திய தேசிய இயக்கம், பகுதி 1: 1857-க்கு 51 வருஷம் முன்பே நடந்த வேலூர் கலகம் (10 ஜூலை 1806). ஒரு தலைப்பாகைக்காக சிப்பாய்கள் எப்படி வெடிச்சாங்க என்ற கதை, சுருக்கமா.

இந்த வீடியோவில்:
• பூலித்தேவன் (1755), கட்டபொம்மன் (1799), கர்னாடக ஒப்பந்தம் (1801)
• நவம்பர் 1805 உடை விதிகள்: வேலூர் கலகத்தின் காரணம்
• 9, 10 ஜூலை 1806: திருமண இரவு, கலகம், மைசூர் கொடி
• கேப்டன் கில்லெஸ்பி, கலகம் அடக்கம், உடை உத்தரவு ரத்து

TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது (அலகு 7: இந்திய தேசிய இயக்கம்). வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

இது 6 பகுதித் தொடரின் முதல் பகுதி. அடுத்த பகுதி: 1857 புரட்சி. தவறவிடாமல் இருக்க TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. படங்கள் கற்பனை ஓவியங்கள், உண்மையான முகங்கள் அல்ல. தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலையும் சரிபார்த்துக் கொள்ளுங்கள்.

#TNPSC #வேலூர்கலகம் #இந்தியதேசியஇயக்கம் #IndianNationalMovement #TNPSCBites"""
TAGSNM1 = ["TNPSC", "வேலூர் கலகம்", "வேலூர் கலகம் 1806", "இந்திய தேசிய இயக்கம்", "பூலித்தேவன்", "கட்டபொம்மன்", "Vellore Mutiny", "Vellore Mutiny 1806", "Indian National Movement", "TNPSC History", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Bites"]
TITLENM2 = "ஒரு வதந்தியால் வெடிச்ச புரட்சி! 1857 | தேசிய இயக்கம் பகுதி 2 | TNPSC"
DESCNM2 = """இந்திய தேசிய இயக்கம், பகுதி 2: 1857 புரட்சி. ஒரு தோட்டாவின் வதந்தி எப்படி ஒரு பேரரசையே உலுக்கிச்சு என்ற கதை, சுருக்கமா.

இந்த வீடியோவில்:
• என்ஃபீல்டு தோட்டா வதந்தி, மங்கள் பாண்டே (29 மார்ச் 1857)
• மீரட் 10 மே, டெல்லி 11 மே, பகதூர் ஷா ஜஃபர்
• வாரிசு இழப்புக் கொள்கை: ஜான்சி, அவத்; ராணி லட்சுமிபாய், நானா சாகிப், தாந்தியா தோப்பே
• டெல்லி முற்றுகை, குவாலியர் போர் (1858)
• இந்திய அரசாங்கச் சட்டம் 1858, விக்டோரியா ராணி அறிக்கை (1 நவம்பர் 1858)

TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது (அலகு 7: இந்திய தேசிய இயக்கம்). வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

இது 6 பகுதித் தொடரின் 2-ம் பகுதி. முந்தைய பகுதி: வேலூர் கலகம் 1806 https://youtube.com/watch?v=pGhqbUHWSGY . அடுத்த பகுதி: காங்கிரஸ் உருவான கதை. TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. படங்கள் கற்பனை ஓவியங்கள், உண்மையான முகங்கள் அல்ல. தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலையும் சரிபார்த்துக் கொள்ளுங்கள்.

#TNPSC #1857புரட்சி #இந்தியதேசியஇயக்கம் #IndianNationalMovement #TNPSCBites"""
TAGSNM2 = ["TNPSC", "1857 புரட்சி", "சிப்பாய் கலகம்", "இந்திய தேசிய இயக்கம்", "மங்கள் பாண்டே", "ராணி லட்சுமிபாய்", "Revolt of 1857", "Sepoy Mutiny", "Mangal Pandey", "Indian National Movement", "TNPSC History", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Bites"]
TITLENM3 = "துப்பாக்கி தோற்றது, கப்பல் புறப்பட்டது! | தேசிய இயக்கம் பகுதி 3 | வ.உ.சி. | TNPSC"
DESCNM3 = """இந்திய தேசிய இயக்கம், பகுதி 3: காங்கிரஸ் உருவான கதை, சுதேசி இயக்கம், கப்பலோட்டிய தமிழன் வ.உ. சிதம்பரம் பிள்ளை. சுருக்கமா, எளிமையா.

இந்த வீடியோவில்:
• இந்திய தேசிய காங்கிரஸ் உருவாக்கம் (28 டிசம்பர் 1885, பம்பாய்), தாதாபாய் நௌரோஜியின் செல்வ வடிகால்
• வங்காளப் பிரிவினை 1905, சுதேசி இயக்கம், 1911 ரத்து
• சூரத் பிளவு 1907
• வ.உ.சி.யின் சுதேசி நீராவிக் கப்பல் கம்பெனி (1906), எஸ்.எஸ். காலியா, எஸ்.எஸ். லாவோ
• வ.உ.சி. கைது (12 மார்ச் 1908), செக்கிழுப்பு, விடுதலை (12 டிசம்பர் 1912)

TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது (அலகு 7: இந்திய தேசிய இயக்கம்). வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

இது 6 பகுதித் தொடரின் 3-ம் பகுதி. பகுதி 1: வேலூர் கலகம் 1806 https://youtube.com/watch?v=pGhqbUHWSGY . பகுதி 2: 1857 புரட்சி https://youtube.com/watch?v=ruRFcvAT5x8 . அடுத்த பகுதி: காந்தி இந்தியா வருகிறார். TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. படங்கள் கற்பனை ஓவியங்கள், உண்மையான முகங்கள் அல்ல. தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலையும் சரிபார்த்துக் கொள்ளுங்கள்.

#TNPSC #வஉசி #இந்தியதேசியஇயக்கம் #IndianNationalMovement #TNPSCBites"""
TAGSNM3 = ["TNPSC", "வ.உ. சிதம்பரம் பிள்ளை", "கப்பலோட்டிய தமிழன்", "இந்திய தேசிய காங்கிரஸ்", "சுதேசி இயக்கம்", "வங்காளப் பிரிவினை", "சூரத் பிளவு", "VOC", "Swadeshi Movement", "Partition of Bengal", "Surat Split", "Indian National Movement", "TNPSC History", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Bites"]
TITLENM4 = "மதுரையில் மாறிய காந்தி! | தேசிய இயக்கம் பகுதி 4 | காந்தி காலம் | TNPSC"
DESCNM4 = """இந்திய தேசிய இயக்கம், பகுதி 4: காந்தி இந்தியா வந்தது முதல் ஒத்துழையாமை இயக்கம் வரை. சுருக்கமா, எளிமையா.

இந்த வீடியோவில்:
• காந்தி இந்தியா திரும்பல் (1915), சம்பாரண் சத்தியாகிரகம் (1917)
• ரௌலட் சட்டம் (18 மார்ச் 1919), ஜாலியன்வாலா பாக் படுகொலை (13 ஏப்ரல் 1919), தாகூர் பட்டம் துறப்பு
• ஒத்துழையாமை, கிலாபத் இயக்கம் (1920)
• மதுரையில் காந்தி வேட்டிக்கு மாறியது (22 செப்டம்பர் 1921)
• சௌரி சௌரா (4 பிப்ரவரி 1922), இயக்கம் நிறுத்தம்

TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது (அலகு 7: இந்திய தேசிய இயக்கம்). வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

இது 6 பகுதித் தொடரின் 4-ம் பகுதி. பகுதி 1: வேலூர் கலகம் https://youtube.com/watch?v=pGhqbUHWSGY . பகுதி 2: 1857 புரட்சி https://youtube.com/watch?v=ruRFcvAT5x8 . பகுதி 3: காங்கிரஸ் மற்றும் வ.உ.சி. https://youtube.com/watch?v=97zIf4xbyAw . அடுத்த பகுதி: உப்புச் சத்தியாகிரகம். TNPSC Bites சேனலை SUBSCRIBE செய்யுங்கள், LIKE செய்யுங்கள்.

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. படங்கள் கற்பனை ஓவியங்கள், உண்மையான முகங்கள் அல்ல. தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலையும் சரிபார்த்துக் கொள்ளுங்கள்.

#TNPSC #காந்தி #இந்தியதேசியஇயக்கம் #IndianNationalMovement #TNPSCBites"""
TAGSNM4 = ["TNPSC", "காந்தி", "மகாத்மா காந்தி", "சம்பாரண் சத்தியாகிரகம்", "ஜாலியன்வாலா பாக்", "ஒத்துழையாமை இயக்கம்", "சௌரி சௌரா", "Gandhi", "Champaran Satyagraha", "Jallianwala Bagh", "Non-Cooperation Movement", "Indian National Movement", "TNPSC History", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Bites"]
TITLENM5 = "ஒரு சிட்டிகை உப்பு, ஒரு பேரரசு! | தேசிய இயக்கம் பகுதி 5 | உப்புச் சத்தியாகிரகம் | TNPSC"
DESCNM5 = """இந்திய தேசிய இயக்கம், பகுதி 5: தண்டி உப்பு யாத்திரையும் ராஜாஜியின் வேதாரண்யம் யாத்திரையும். சுருக்கமா, எளிமையா.

இந்த வீடியோவில்:
• உப்புச் சட்டம் 1882, உப்பு வரி (அரசு வருமானத்தில் 8.2%)
• இர்வினுக்கு காந்தியின் கடிதம் (2 மார்ச் 1930, 11 கோரிக்கைகள்)
• தண்டி யாத்திரை (12 மார்ச் 1930, 78 தொண்டர்கள், சுமார் 387 கி.மீ.), சட்ட மீறல் 6 ஏப்ரல் 1930
• ராஜாஜியின் வேதாரண்யம் யாத்திரை (13 ஏப்ரல் முதல் 28 ஏப்ரல் 1930)
• தரசனா, சரோஜினி நாயுடு, வெப் மில்லர்; காந்தி-இர்வின் ஒப்பந்தம் 1931

TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது (அலகு 7: இந்திய தேசிய இயக்கம்). வீடியோவின் இறுதியில் 5 முக்கியத் தேர்வுக் குறிப்புகள் உள்ளன.

இது 6 பகுதித் தொடரின் 5-ம் பகுதி. பகுதி 1: வேலூர் கலகம் https://youtube.com/watch?v=pGhqbUHWSGY . பகுதி 2: 1857 புரட்சி https://youtube.com/watch?v=ruRFcvAT5x8 . பகுதி 3: காங்கிரஸ் மற்றும் வ.உ.சி. https://youtube.com/watch?v=97zIf4xbyAw . பகுதி 4: காந்தி காலம் https://youtube.com/watch?v=9ZTUjCeiAcg . அடுத்த, இறுதிப் பகுதி: வெள்ளையனே வெளியேறு மற்றும் சுதந்திரம். TNPSC Bites சேனலை சப்ஸ்கிரைப் பண்ணுங்க.

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. படங்கள் கற்பனை ஓவியங்கள், உண்மையான முகங்கள் அல்ல. தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலையும் சரிபார்த்துக் கொள்ளுங்கள்.

#TNPSC #உப்புசத்தியாகிரகம் #இந்தியதேசியஇயக்கம் #IndianNationalMovement #TNPSCBites"""
TAGSNM5 = ["TNPSC", "உப்புச் சத்தியாகிரகம்", "தண்டி யாத்திரை", "வேதாரண்யம் உப்புச் சத்தியாகிரகம்", "ராஜாஜி", "காந்தி-இர்வின் ஒப்பந்தம்", "Salt March", "Dandi March", "Vedaranyam March", "Gandhi Irwin Pact", "Indian National Movement", "TNPSC History", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Bites"]
TITLENM6 = "செய் அல்லது செத்து மடி! வெள்ளையனே வெளியேறு முதல் நள்ளிரவு சுதந்திரம் வரை | தேசிய இயக்கம் பகுதி 6 | TNPSC"
DESCNM6 = """இந்திய தேசிய இயக்கம், இறுதிப் பகுதி 6: வெள்ளையனே வெளியேறு இயக்கம் முதல் 15 ஆகஸ்ட் 1947 சுதந்திரம் வரை. சுருக்கமா, எளிமையா.

இந்த வீடியோவில்:
• கிரிப்ஸ் தூதுக்குழு (மார்ச் 1942)
• வெள்ளையனே வெளியேறு தீர்மானம் (8 ஆகஸ்ட் 1942, கோவாலியா டேங்க் மைதானம்), 'செய் அல்லது செத்து மடி'
• அருணா ஆசஃப் அலி, மாதங்கினி ஹஸ்ரா, உஷா மேத்தாவின் காங்கிரஸ் வானொலி
• ஐ.என்.ஏ விசாரணை 1945, கடற்படை கலகம் 1946, கேபினட் மிஷன் 1946
• மவுண்ட்பேட்டன் திட்டம் (3 ஜூன் 1947), ராட்கிளிஃப் கோடு, சுதந்திரம் 15 ஆகஸ்ட் 1947

TNPSC Group 1, 2, 4 தேர்வுக்கும் பயனுள்ளது (அலகு 7: இந்திய தேசிய இயக்கம்). வீடியோவின் இறுதியில் தேர்வுக் குறிப்புகள் உள்ளன.

இது 6 பகுதித் தொடரின் இறுதிப் பகுதி. பகுதி 1: வேலூர் கலகம் https://youtube.com/watch?v=pGhqbUHWSGY . பகுதி 2: 1857 புரட்சி https://youtube.com/watch?v=ruRFcvAT5x8 . பகுதி 3: காங்கிரஸ் மற்றும் வ.உ.சி. https://youtube.com/watch?v=97zIf4xbyAw . பகுதி 4: காந்தி காலம் https://youtube.com/watch?v=9ZTUjCeiAcg . பகுதி 5: உப்புச் சத்தியாகிரகம் https://youtube.com/watch?v=GIaFMnNoRvw . TNPSC Bites சேனலை சப்ஸ்கிரைப் பண்ணுங்க.

குறிப்பு: இந்த வீடியோவில் உள்ள படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை. படங்கள் கற்பனை ஓவியங்கள், உண்மையான முகங்கள் அல்ல. தேர்வுக்குப் படிக்கும்போது உங்கள் பாடநூலையும் சரிபார்த்துக் கொள்ளுங்கள்.

#TNPSC #வெள்ளையனேவெளியேறு #இந்தியதேசியஇயக்கம் #IndianNationalMovement #TNPSCBites"""
TAGSNM6 = ["TNPSC", "வெள்ளையனே வெளியேறு இயக்கம்", "செய் அல்லது செத்து மடி", "இந்திய சுதந்திரம்", "ஆகஸ்ட் 15 1947", "Quit India Movement", "Do or Die", "Cripps Mission", "Cabinet Mission", "Mountbatten Plan", "Indian Independence", "Indian National Movement", "TNPSC History", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Bites"]
TITLE, DESC, TAGS = {"nm6": (TITLENM6, DESCNM6, TAGSNM6), "nm5": (TITLENM5, DESCNM5, TAGSNM5), "nm4": (TITLENM4, DESCNM4, TAGSNM4), "nm3": (TITLENM3, DESCNM3, TAGSNM3), "nm2": (TITLENM2, DESCNM2, TAGSNM2), "nm1": (TITLENM1, DESCNM1, TAGSNM1), "con5": (TITLECON5, DESCCON5, TAGSCON5), "con4": (TITLECON4, DESCCON4, TAGSCON4), "con3": (TITLECON3, DESCCON3, TAGSCON3), "con2": (TITLECON2, DESCCON2, TAGSCON2), "con1": (TITLECON1, DESCCON1, TAGSCON1), "tn6": (TITLETN6, DESCTN6, TAGSTN6), "tn5": (TITLETN5, DESCTN5, TAGSTN5), "tn4": (TITLETN4, DESCTN4, TAGSTN4), "tn3": (TITLETN3, DESCTN3, TAGSTN3), "tn2": (TITLETN2, DESCTN2, TAGSTN2), "tn1": (TITLETN1, DESCTN1, TAGSTN1), "delhi1": (TITLE1, DESC1, TAGS1), "delhi3": (TITLE3, DESC3, TAGS3),
                     "delhi4": (TITLE4, DESC4, TAGS4)}.get(NAME, (TITLE2, DESC2, TAGS2))
if DAILY:
    TITLE, DESC, TAGS = _m["title"], _m["desc"], _m["tags"]; PLAYLIST = _m.get("playlist", PLAYLIST)

if os.environ.get("THUMB_ONLY_ID"):   # video already on YouTube: only replace its thumbnail with the one just made
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    import seo_meta
    yt = build("youtube", "v3", credentials=Credentials(None, refresh_token=P.env("YT_REFRESH_TOKEN"), token_uri="https://oauth2.googleapis.com/token",
               client_id=P.env("YT_CLIENT_ID"), client_secret=P.env("YT_CLIENT_SECRET"), scopes=["https://www.googleapis.com/auth/youtube.force-ssl"]))
    P.log(f"thumbnail replaced on {os.environ['THUMB_ONLY_ID']}: {seo_meta.set_thumbnail(yt, os.environ['THUMB_ONLY_ID'].strip(), thumb)}")
    if os.environ.get("TITLE_TOO") == "1":   # also put the new SEO title + tags (from the episode json) on the already-uploaded video
        vid = os.environ["THUMB_ONLY_ID"].strip()
        sn = yt.videos().list(part="snippet", id=vid).execute()["items"][0]["snippet"]
        sn["title"] = TITLE[:100]; sn["tags"] = TAGS
        yt.videos().update(part="snippet", body={"id": vid, "snippet": {k: sn[k] for k in ("title", "description", "categoryId", "tags") if k in sn}}).execute()
        P.log(f"title updated on {vid}: {TITLE[:100]}")
elif os.environ.get("UPLOAD") == "1":
    UPLOAD_FILE = VIDEO
    if not re.fullmatch(r"(delhi[1-4]|tn[1-6])", NAME):   # owner 2026-11-23: new videos get animated LIKE / SUBSCRIBE buttons (the Shorts are cut from the clean file)
        sys.path.insert(0, "tools/story")
        import cta
        UPLOAD_FILE = OUT / f"{NAME}_cta.mp4"
        cta.long_video(VIDEO, UPLOAD_FILE, P.duration(VIDEO))
        P.log(f"LIKE / SUBSCRIBE animation added: {UPLOAD_FILE.stat().st_size // 1024 // 1024} MB")
    P.META_COPY[str(UPLOAD_FILE)] = VIDEO   # Facebook / Instagram get the master without the YouTube LIKE / SUBSCRIBE buttons
    vid = P.upload(UPLOAD_FILE, TITLE, DESC, TAGS, thumb=thumb, when=os.environ.get('PUBLISH_AT') or None)   # PUBLISH_AT (UTC ISO): stays Private until then, then Public
    (OUT / "uploaded.txt").write_text(f"https://youtube.com/watch?v={vid}")
    if vid:
        P.add_to_playlists(vid, [PLAYLIST])
        add_captions(vid)
        upload_shorts(vid)
    P.log(f"DONE https://youtube.com/watch?v={vid}")
else:
    P.log("preview only: nothing uploaded (UPLOAD is not 1)")
    if os.environ.get("SHORT_PREVIEW"):   # test: cut Short k of this video to a file (kept on the story-thumb branch); nothing goes to YouTube
        import json
        a, b, hook, topic = json.loads(Path(f"tools/story/{NAME}.json").read_text(encoding="utf-8"))["shorts"][int(os.environ["SHORT_PREVIEW"]) - 1]
        subprocess.run([sys.executable, "tools/story/shorts_cut.py", str(VIDEO), NAME, str(a), str(b), hook, str(OUT / "preview_short.mp4")], check=True)
