"""Adds one line with the master story playlist link at the top of the description of every video in that playlist.
Nothing else in the description, title or tags changes. A video that already has the line is skipped."""
import os, time
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

MASTER = "TNPSC வரலாற்றுக் கதைகள் – எல்லா பகுதிகளும் வரிசையாக"
creds = Credentials(None, refresh_token=os.environ["YT_REFRESH_TOKEN"], token_uri="https://oauth2.googleapis.com/token",
                    client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"])
yt = build("youtube", "v3", credentials=creds)

pid, tok = None, None
while True:
    r = yt.playlists().list(part="snippet", mine=True, maxResults=50, pageToken=tok).execute()
    pid = pid or next((p["id"] for p in r["items"] if p["snippet"]["title"] == MASTER), None); tok = r.get("nextPageToken")
    if pid or not tok: break
if not pid: raise SystemExit("master playlist not found")
link = f"https://www.youtube.com/playlist?list={pid}"
line = f"▶️ எல்லா பகுதிகளும் வரிசையாக பார்க்க: {link}"
print("playlist:", link)

ids, tok = [], None
while True:
    r = yt.playlistItems().list(part="contentDetails", playlistId=pid, maxResults=50, pageToken=tok).execute()
    ids += [i["contentDetails"]["videoId"] for i in r["items"]]; tok = r.get("nextPageToken")
    if not tok: break

done = 0
for v in yt.videos().list(part="snippet", id=",".join(ids)).execute()["items"]:
    sn = v["snippet"]
    if pid in sn.get("description", ""):
        print("already has the link:", sn["title"][:60]); continue
    body = {"id": v["id"], "snippet": {"title": sn["title"], "categoryId": sn["categoryId"], "description": line + "\n\n" + sn.get("description", "")}}
    for k in ("tags", "defaultLanguage", "defaultAudioLanguage"):
        if sn.get(k): body["snippet"][k] = sn[k]
    yt.videos().update(part="snippet", body=body).execute()
    done += 1; print("link added:", sn["title"][:60]); time.sleep(1)
print(f"done: {done} of {len(ids)} videos updated")
