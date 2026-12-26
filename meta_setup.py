"""One-time: set the Facebook Page picture, cover and About text. Prints what Facebook answers (no secrets)."""
import os, requests
G = "https://graph.facebook.com/v21.0"
tok, page = os.environ["META_PAGE_TOKEN"], os.environ["FB_PAGE_ID"]
ABOUT = "TNPSC தேர்வுக்கான தினசரி Shorts, நடப்பு நிகழ்வுகள், Aptitude, தமிழ்நாடு வரலாறு. தினமும் 3 Shorts, ஒரு முழு வீடியோ. YouTube: @tnpsc_bites"
def show(name, r): print(f"[setup] {name}: {r.status_code} {r.text[:300]}", flush=True)
with open("assets/meta/profile.png", "rb") as f:
    show("picture", requests.post(f"{G}/{page}/picture", data={"access_token": tok}, files={"source": f}, timeout=120))
with open("assets/meta/cover.jpg", "rb") as f:
    ph = requests.post(f"{G}/{page}/photos", data={"access_token": tok, "published": "false"}, files={"source": f}, timeout=120)
    show("cover photo upload", ph)
try:
    show("cover set", requests.post(f"{G}/{page}", data={"access_token": tok, "cover": ph.json()["id"], "offset_y": 0}, timeout=60))
except Exception as e:
    print("[setup] cover skipped", e)
show("about", requests.post(f"{G}/{page}", data={"access_token": tok, "about": ABOUT, "description": ABOUT}, timeout=60))
