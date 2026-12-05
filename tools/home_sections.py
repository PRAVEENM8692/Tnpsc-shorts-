"""Channel home tab: puts the master playlist (all story videos in order) as the first section. Shows the sections before and after.
Nothing else on the home tab is removed."""
import os
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

MASTER = "TNPSC வரலாற்றுக் கதைகள் – எல்லா பகுதிகளும் வரிசையாக"
creds = Credentials(None, refresh_token=os.environ["YT_REFRESH_TOKEN"], token_uri="https://oauth2.googleapis.com/token",
                    client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"])
yt = build("youtube", "v3", credentials=creds)

def show(tag):
    secs = yt.channelSections().list(part="snippet,contentDetails", mine=True).execute().get("items", [])
    secs.sort(key=lambda s: s["snippet"].get("position", 0))
    print(f"--- home sections {tag}")
    for s in secs: print(f"  {s['snippet'].get('position')}: {s['snippet']['type']} {s.get('contentDetails', {}).get('playlists', '')}")
    return secs

pid = None; tok = None
while not pid:
    r = yt.playlists().list(part="snippet", mine=True, maxResults=50, pageToken=tok).execute()
    pid = next((p["id"] for p in r["items"] if p["snippet"]["title"] == MASTER), None); tok = r.get("nextPageToken")
    if not tok: break
if not pid: raise SystemExit("master playlist not found")
print("master playlist:", pid)

secs = show("before")
mine = next((s for s in secs if pid in s.get("contentDetails", {}).get("playlists", [])), None)
body = {"snippet": {"type": "singlePlaylist", "position": 0}, "contentDetails": {"playlists": [pid]}}
if mine:
    body["id"] = mine["id"]; yt.channelSections().update(part="snippet,contentDetails", body=body).execute(); print("moved to the top")
else:
    yt.channelSections().insert(part="snippet,contentDetails", body=body).execute(); print("added at the top")
show("after")
