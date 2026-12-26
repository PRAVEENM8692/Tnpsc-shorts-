"""Cross-post a finished video to the TNPSC BITES Facebook Page (Reel or video) and Instagram (Reel).

Needs these environment values (GitHub secrets): META_PAGE_TOKEN, FB_PAGE_ID, IG_USER_ID.
Every function is safe to call: a failure is logged and returned, never raised, so the YouTube upload is never affected.

Use:  python meta_post.py check
      python meta_post.py post VIDEO.mp4 "caption" [--kind short|long] [--no-ig] [--no-fb]
"""
import os
import re
import sys
import time
import json
import requests

GRAPH = "https://graph.facebook.com/v21.0"
RUPLOAD = "https://rupload.facebook.com/v21.0"


def _env(k):
    return (os.environ.get(k) or "").strip()


def enabled():
    return bool(_env("META_PAGE_TOKEN") and _env("FB_PAGE_ID"))


def _log(m):
    print(f"[meta] {m}", flush=True)


def check():
    """Confirm the token works and shows which Page / Instagram account it belongs to. No secrets are printed."""
    tok = _env("META_PAGE_TOKEN")
    if not tok:
        _log("META_PAGE_TOKEN is empty")
        return False
    r = requests.get(f"{GRAPH}/{_env('FB_PAGE_ID')}", params={"fields": "id,name,instagram_business_account", "access_token": tok}, timeout=30)
    _log(f"page lookup: {r.status_code} {r.text[:300]}")
    d = requests.get(f"{GRAPH}/debug_token", params={"input_token": tok, "access_token": tok}, timeout=30)
    try:
        j = d.json().get("data", {})
        _log(f"token type={j.get('type')} valid={j.get('is_valid')} expires_at={j.get('expires_at')} scopes={j.get('scopes')}")
    except Exception:
        _log(f"debug_token: {d.status_code} {d.text[:200]}")
    return r.status_code == 200


def fb_reel(path, caption):
    """Facebook Reel: start -> upload bytes -> finish (publish)."""
    tok, page = _env("META_PAGE_TOKEN"), _env("FB_PAGE_ID")
    r = requests.post(f"{GRAPH}/{page}/video_reels", data={"upload_phase": "start", "access_token": tok}, timeout=60)
    r.raise_for_status()
    vid = r.json()["video_id"]
    size = os.path.getsize(path)
    with open(path, "rb") as f:
        u = requests.post("https://rupload.facebook.com/video-upload/v21.0/" + str(vid), headers={"Authorization": f"OAuth {tok}", "offset": "0", "file_size": str(size)},
                          data=f, timeout=600)
    u.raise_for_status()
    fin = requests.post(f"{GRAPH}/{page}/video_reels", data={
        "upload_phase": "finish", "video_id": vid, "video_state": "PUBLISHED", "description": caption[:2000],
        "access_token": tok}, timeout=120)
    fin.raise_for_status()
    _log(f"facebook reel published: video_id={vid}")
    return vid


def fb_video(path, title, description):
    """Facebook normal (long) video on the Page."""
    tok, page = _env("META_PAGE_TOKEN"), _env("FB_PAGE_ID")
    with open(path, "rb") as f:
        r = requests.post(f"https://graph-video.facebook.com/v21.0/{page}/videos",
                          data={"title": title[:250], "description": description[:5000], "access_token": tok},
                          files={"source": f}, timeout=1800)
    r.raise_for_status()
    vid = r.json().get("id")
    _log(f"facebook video published: id={vid}")
    return vid


def _host_public(path):
    """Instagram needs a public https link to the video: push it to the throw-away side branch meta-media of this public repo and use the raw link."""
    import shutil, subprocess, tempfile, hashlib
    repo, gtok = _env("GITHUB_REPOSITORY"), _env("GITHUB_TOKEN")
    if not (repo and gtok):
        raise RuntimeError("GITHUB_REPOSITORY / GITHUB_TOKEN missing: cannot host the video for Instagram")
    name = hashlib.md5(str(path).encode()).hexdigest()[:10] + ".mp4"
    d = tempfile.mkdtemp()
    shutil.copy(path, os.path.join(d, name))
    run = lambda *c: subprocess.run(c, cwd=d, check=True, capture_output=True, text=True)
    run("git", "init", "-q", "-b", "meta-media")
    run("git", "config", "user.name", "shorts-bot")
    run("git", "config", "user.email", "shorts-bot@users.noreply.github.com")
    run("git", "add", name)
    run("git", "commit", "-q", "-m", "media for Instagram")
    run("git", "push", "-q", "-f", f"https://x-access-token:{gtok}@github.com/{repo}.git", "meta-media")
    return f"https://raw.githubusercontent.com/{repo}/meta-media/{name}"


def ig_reel(path, caption, url=None):
    """Instagram Reel from a public video link (url, or the file hosted on the meta-media branch)."""
    tok, ig = _env("META_PAGE_TOKEN"), _env("IG_USER_ID")
    url = url or _host_public(path)
    r = requests.post(f"{GRAPH}/{ig}/media", data={"media_type": "REELS", "video_url": url, "caption": caption[:2200],
                                                    "share_to_feed": "true", "access_token": tok}, timeout=60)
    r.raise_for_status()
    cid = r.json()["id"]
    for _ in range(90):   # wait until Instagram has fetched and processed the video
        s = requests.get(f"{GRAPH}/{cid}", params={"fields": "status_code,status", "access_token": tok}, timeout=30).json()
        code = s.get("status_code")
        if code == "FINISHED":
            break
        if code in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"instagram processing failed: {s}")
        time.sleep(10)
    p = requests.post(f"{GRAPH}/{ig}/media_publish", data={"creation_id": cid, "access_token": tok}, timeout=120)
    p.raise_for_status()
    _log(f"instagram reel published: id={p.json().get('id')}")
    return p.json().get("id")


def clean_caption(c, limit=400):
    """Facebook's quality check wants 10-400 characters and no links (links count as engagement bait): drop URLs, cut at a line / sentence end."""
    c = re.sub(r"https?://\S+", "", c)
    c = re.sub(r"[ \t]+\n", "\n", c)
    c = re.sub(r"\n{3,}", "\n\n", c).strip()
    if len(c) > limit:
        cut = c[:limit]
        k = max(cut.rfind("\n"), cut.rfind("."), cut.rfind("!"), cut.rfind("?"))
        c = (cut[:k + 1] if k > limit * 0.5 else cut).strip()
    return c


def post(path, caption, kind="short", title=None, fb=True, ig=True, ig_url=None):
    """Post one finished video. kind 'short' -> FB Reel + IG Reel; 'long' -> FB video + IG Reel. Never raises."""
    caption = clean_caption(caption)
    out = {}
    if not enabled():
        _log("not set up (META_PAGE_TOKEN / FB_PAGE_ID missing): skipped")
        return out
    path = str(path)
    if fb:
        try:
            out["fb"] = fb_reel(path, caption) if kind == "short" else fb_video(path, title or caption.split("\n")[0], caption)
        except Exception as e:
            _log(f"facebook failed: {str(e)[:300]} {getattr(getattr(e, 'response', None), 'text', '')[:300]}")
    if ig and _env("IG_USER_ID"):   # Instagram takes Reels up to 15 minutes through the API, so Long videos go too
        try:
            out["ig"] = ig_reel(path, caption, ig_url)
        except Exception as e:
            _log(f"instagram failed: {str(e)[:300]} {getattr(getattr(e, 'response', None), 'text', '')[:300]}")
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "check":
        sys.exit(0 if check() else 1)
    if a[0] == "post":
        kind = a[a.index("--kind") + 1] if "--kind" in a else "short"
        print(json.dumps(post(a[1], a[2], kind, fb="--no-fb" not in a, ig="--no-ig" not in a)))
