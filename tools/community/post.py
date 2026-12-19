"""YouTube community posts for TNPSC Bites (owner 2026-12-19: latest TNPSC updates, channel updates, festival wishes).
MODE=check: only lists the channel's posts to see whether this Google Cloud project may use the posts API.
MODE=post: publishes tools/community/queue.json's entry for today (IST) if it was not posted yet; text only, or with one image."""
import datetime as dt, json, os, sys
from pathlib import Path


class P:   # tiny stand-ins so this script needs no pipeline dependencies
    env = staticmethod(lambda k: os.environ[k])
    log = staticmethod(lambda m: print(m, flush=True))
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

yt = build("youtube", "v3", credentials=Credentials(None, refresh_token=P.env("YT_REFRESH_TOKEN"), token_uri="https://oauth2.googleapis.com/token",
           client_id=P.env("YT_CLIENT_ID"), client_secret=P.env("YT_CLIENT_SECRET"), scopes=["https://www.googleapis.com/auth/youtube.force-ssl"]),
           static_discovery=False)
ch = yt.channels().list(part="id", mine=True).execute()["items"][0]["id"]
mode = os.environ.get("MODE", "check")
import requests
from google.auth.transport.requests import Request
_cr = yt._http.credentials
_cr.refresh(Request())
H = {"Authorization": f"Bearer {_cr.token}"}
API = "https://youtube.googleapis.com/youtube/v3/posts"


def call(method, **kw):   # the posts API is not in the public discovery document yet, so plain REST
    r = requests.request(method, API, headers=H, timeout=60, **kw)
    if r.status_code >= 300:
        raise RuntimeError(f"HTTP {r.status_code}: {r.text[:400]}")
    return r.json()


try:
    if mode == "check":
        r = call("GET", params={"part": "snippet", "channelId": ch, "maxResults": 5})
        P.log(f"posts API OK: {len(r.get('items', []))} recent posts seen")
        sys.exit(0)
    q = Path("tools/community/queue.json"); done = Path("tools/community/posted.json")
    today = (dt.datetime.utcnow() + dt.timedelta(hours=5, minutes=30)).strftime("%Y-%m-%d")
    posted = json.loads(done.read_text()) if done.exists() else []
    items = [x for x in json.loads(q.read_text(encoding="utf-8")).get(today, []) if x["id"] not in posted]
    for it in items:
        body = {"snippet": {"channelId": ch, "textDisplay": it["text"]}}
        r = call("POST", params={"part": "snippet"}, json=body)
        posted.append(it["id"]); P.log(f"posted {it['id']}: {r.get('id')}")
    done.write_text(json.dumps(posted))
    if not items:
        P.log(f"nothing queued for {today}")
except Exception as e:
    P.log(f"POSTS API FAILED: {str(e)[:500]}")
    sys.exit(1)
