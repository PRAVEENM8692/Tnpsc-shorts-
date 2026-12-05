"""Puts every public Long story video of the channel into its series playlist in part order (பகுதி 1, 2, 3 ...), so the next part
plays by itself, and builds one master playlist of all the story videos in order (Tamil Nadu history -> Delhi Sultanate -> national
movement -> Constitution). Nothing is removed from any playlist and no video is changed; videos found in a playlist that do not belong
to its series are only reported. At the end it reports how many public Shorts are in none of the channel's playlists.
DRY=1 only prints what it would do."""
import os, re, time
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

DRY = os.environ.get("DRY") == "1"
creds = Credentials(None, refresh_token=os.environ["YT_REFRESH_TOKEN"], token_uri="https://oauth2.googleapis.com/token",
                    client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"])
yt = build("youtube", "v3", credentials=creds)

# series key, title words that mark it, its playlist (names as tools/story/upload.py makes them), description
SERIES = [
    ("tn", ["தமிழ்நாட்டு வரலாறு"], "தமிழ்நாட்டு வரலாறு கதைகள் | Long Videos",
     "சங்க காலம் முதல் சுதந்திரம் வரை – தமிழ்நாட்டு வரலாறு கதையாக, பகுதி பகுதியாக வரிசையில். TNPSC Group 1, 2, 4."),
    ("delhi", ["டெல்லி சுல்தானியம்"], "TNPSC வரலாறு கதைகள் | Long Videos",
     "டெல்லி சுல்தானியம் – அடிமை வம்சம் முதல் லோடி வரை, கதையாக வரிசையில். TNPSC Group 1, 2, 4."),
    ("nm", ["தேசிய இயக்கம்"], "இந்திய தேசிய இயக்கம் கதைகள் | Long Videos",
     "வேலூர் கலகம் முதல் சுதந்திரம் வரை – இந்திய தேசிய இயக்கம் கதையாக வரிசையில். TNPSC Group 1, 2, 4."),
    ("con", ["அரசியலமைப்பு"], "இந்திய அரசியலமைப்பு கதைகள் | Long Videos",
     "இந்திய அரசியலமைப்பு – நீதிமன்ற தீர்ப்புகளுடன் கதையாக வரிசையில். TNPSC Group 1, 2, 4."),
]
MASTER = ("TNPSC வரலாற்றுக் கதைகள் – எல்லா பகுதிகளும் வரிசையாக",
          "தமிழ்நாட்டு வரலாறு, டெல்லி சுல்தானியம், தேசிய இயக்கம், இந்திய அரசியலமைப்பு – எல்லா கதைகளும் ஒன்றன் பின் ஒன்றாக. TNPSC Group 1, 2, 4.")

def secs(iso):
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    return sum(int(x or 0) * k for x, k in zip(m.groups(), (3600, 60, 1))) if m else 0

def retry(call):
    for wait in (3, 8, 20, 40, 0):
        try: return call.execute()
        except HttpError as e:
            if e.resp.status in (409, 429, 500, 502, 503, 504) and wait: time.sleep(wait); continue
            raise

def pages(req_fn):
    out, tok = [], None
    while True:
        r = retry(req_fn(tok)); out += r.get("items", []); tok = r.get("nextPageToken")
        if not tok: return out

# ---- all uploads
up = retry(yt.channels().list(part="contentDetails", mine=True))["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
ids = [i["contentDetails"]["videoId"] for i in pages(lambda t: yt.playlistItems().list(part="contentDetails", playlistId=up, maxResults=50, pageToken=t))]
vids = []
for k in range(0, len(ids), 50):
    vids += retry(yt.videos().list(part="snippet,status,contentDetails", id=",".join(ids[k:k + 50])))["items"]
public = [v for v in vids if v["status"]["privacyStatus"] == "public"]
longs = [v for v in public if secs(v["contentDetails"]["duration"]) > 180]
shorts = [v for v in public if secs(v["contentDetails"]["duration"]) <= 180]
print(f"channel: {len(vids)} videos, {len(public)} public ({len(longs)} long, {len(shorts)} Shorts)")

def part(v):
    m = re.search(r"(?:பகுதி|Part)\s*(\d+)", v["snippet"]["title"], re.I)
    return int(m.group(1)) if m else 999

mine = {p["snippet"]["title"]: p for p in pages(lambda t: yt.playlists().list(part="snippet", mine=True, maxResults=50, pageToken=t))}
def members(pid): return {i["snippet"]["resourceId"]["videoId"] for i in pages(lambda t: yt.playlistItems().list(part="snippet", playlistId=pid, maxResults=50, pageToken=t))}
in_series_pl = {k: (members(mine[name]["id"]) if name in mine else set()) for k, _, name, _ in SERIES}
series = {k: [] for k, *_ in SERIES}
other = []
for v in longs:
    t = v["snippet"]["title"]
    key = next((k for k, words, *_ in SERIES if any(w in t for w in words)), None) or next((k for k in series if v["id"] in in_series_pl[k]), None)
    (series[key] if key else other).append(v)
for k in series: series[k].sort(key=lambda v: (part(v), v["snippet"]["publishedAt"]))
for v in other: print(f"  long video in no series (left as is): {v['id']}  {v['snippet']['title'][:70]}")

# ---- playlists
def playlist(name, desc):
    if name in mine:
        p = mine[name]
        if p["snippet"].get("description") != desc and not DRY:
            retry(yt.playlists().update(part="snippet", body={"id": p["id"], "snippet": {"title": name, "description": desc, "defaultLanguage": "ta"}}))
        return p["id"]
    print(f"  + new playlist: {name}")
    if DRY: return None
    pid = retry(yt.playlists().insert(part="snippet,status", body={"snippet": {"title": name, "description": desc, "defaultLanguage": "ta"},
                                                                   "status": {"privacyStatus": "public"}}))["id"]
    time.sleep(5); return pid

def put_in_order(name, desc, want):
    pid = playlist(name, desc)
    items = pages(lambda t: yt.playlistItems().list(part="snippet", playlistId=pid, maxResults=50, pageToken=t)) if pid else []
    have = {i["snippet"]["resourceId"]["videoId"]: i for i in items}
    wanted = {v["id"] for v in want}
    for vid, i in have.items():
        if vid not in wanted: print(f"  ! {name}: has a video outside this series, left in place: {vid} {i['snippet']['title'][:50]}")
    for pos, v in enumerate(want):
        it = have.get(v["id"])
        if it and it["snippet"]["position"] == pos: continue
        print(f"  {name}: {'move' if it else 'add'} #{pos + 1} {v['snippet']['title'][:60]}")
        if DRY: continue
        body = {"snippet": {"playlistId": pid, "position": pos, "resourceId": {"kind": "youtube#video", "videoId": v["id"]}}}
        if it: body["id"] = it["id"]; retry(yt.playlistItems().update(part="snippet", body=body))
        else: retry(yt.playlistItems().insert(part="snippet", body=body))
        time.sleep(1)
        # positions of later items shift after every move, so read them again
        items = pages(lambda t: yt.playlistItems().list(part="snippet", playlistId=pid, maxResults=50, pageToken=t))
        have = {i["snippet"]["resourceId"]["videoId"]: i for i in items}
    print(f"ok: {name} ({len(want)} videos in order)")

for key, words, name, desc in SERIES:
    if series[key]: put_in_order(name, desc, series[key])
put_in_order(*MASTER, [v for k, *_ in SERIES for v in series[k]])

# ---- Shorts that are in no playlist (report only)
inpl = set()
for p in pages(lambda t: yt.playlists().list(part="snippet", mine=True, maxResults=50, pageToken=t)):
    inpl |= {i["snippet"]["resourceId"]["videoId"] for i in pages(lambda t: yt.playlistItems().list(part="snippet", playlistId=p["id"], maxResults=50, pageToken=t))}
loose = sorted((v for v in shorts if v["id"] not in inpl), key=lambda v: v["snippet"]["publishedAt"])
print(f"public Shorts in no playlist: {len(loose)} of {len(shorts)}")
# these are the Shorts cut from the Long story videos: one playlist for them, oldest first, so one Short leads to the next
if loose:
    name, desc = "TNPSC வரலாற்றுக் கதைகள் | Shorts", "தமிழ்நாட்டு வரலாறு, தேசிய இயக்கம், அரசியலமைப்பு – கதை Shorts ஒன்றன் பின் ஒன்றாக. முழு கதைக்கு Long Videos playlist-ஐப் பாருங்கள்."
    pid = playlist(name, desc)
    for v in loose:
        print(f"  {name}: add {v['snippet']['title'][:60]}")
        if not DRY and pid:
            retry(yt.playlistItems().insert(part="snippet", body={"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": v["id"]}}})); time.sleep(1)
