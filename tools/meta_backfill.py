"""Posts a few OLD story Long videos per run to the Facebook Page and Instagram (oldest queue first), so the Page fills up slowly.
The clean masters (no YouTube buttons) live on the side branches story-<name> of this repo. Done names are listed in meta_backfill_done.txt."""
import json, os, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import meta_post

ORDER = ["con1", "con2", "con3", "con4", "con5", "nm1", "nm2", "nm3", "delhi2", "delhi3", "delhi4",
         "d001", "d002", "d003", "d004", "d005", "d006", "d007", "d008", "d009"]
N = int(os.environ.get("COUNT") or 2)
done_f = Path("meta_backfill_done.txt")
done = set(done_f.read_text().split()) if done_f.exists() else set()
ONLY_IG = os.environ.get("ONLY_IG", "").strip()   # repost one name to Instagram only (after a failed Instagram step)
todo = [ONLY_IG] if ONLY_IG else [n for n in ORDER if n not in done][:N]
print("to post:", todo)
for name in todo:
    r = subprocess.run(["git", "fetch", "--depth", "1", "origin", f"story-{name}"], capture_output=True, text=True)
    if r.returncode:
        print(name, "no branch, skipped:", r.stderr[:120]); done.add(name); continue
    f = Path(f"/tmp/{name}.mp4")
    show = subprocess.run(["git", "show", f"FETCH_HEAD:{name}.mp4"], capture_output=True)
    if show.returncode or not show.stdout:
        print(name, "no video on the branch, skipped"); done.add(name); continue
    f.write_bytes(show.stdout)
    title = json.loads(Path(f"tools/story/{name}.json").read_text(encoding="utf-8")).get("title", name)
    cap = f"{title}\n\nTNPSC Group 1, 2, 4 தேர்வுக்கு பயனுள்ளது.\n\n▶ தினமும் புதிய வீடியோக்கள் YouTube-ல: @tnpsc_bites\nhttps://www.youtube.com/@tnpsc_bites\n\n#TNPSC #TNPSCBites #TamilNadu"
    res = meta_post.post(f, cap, "long", title=title, fb=not ONLY_IG,
                        ig_url=f"https://raw.githubusercontent.com/{os.environ['GITHUB_REPOSITORY']}/story-{name}/{name}.mp4")
    print(name, res)
    if res.get("fb") or res.get("ig"):
        done.add(name)
done_f.write_text("\n".join(sorted(done)) + "\n")
