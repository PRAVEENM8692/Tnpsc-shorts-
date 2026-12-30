"""Posts a few OLD Shorts that were cut from the story Long videos to the Facebook Page (Reels) and Instagram (Reels), oldest first.
Each Short is cut again from the clean master on the side branch story-<name> (no LIKE / SUBSCRIBE buttons, no closing card).
Done keys "name:k" are kept in meta_backfill_shorts_done.txt."""
import json, os, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import meta_post

# newest daily Long videos first (their Shorts are cut only for Facebook / Instagram, never uploaded to YouTube), then the older series
NEW = sorted((p.stem for p in Path("tools/story").glob("d[0-9][0-9][0-9].json") if json.loads(p.read_text(encoding="utf-8")).get("meta_shorts")), reverse=True)
ORDER = NEW + ["con1", "con2", "con3", "con4", "con5", "nm1", "nm2", "nm3", "delhi2", "delhi3", "delhi4"]
N = int(os.environ.get("COUNT") or 3)
GAP = int(os.environ.get("GAP_SECONDS") or 900)   # a pause between two posts so the Page is not flooded
done_f = Path("meta_backfill_shorts_done.txt")
done = set(done_f.read_text().split()) if done_f.exists() else set()
todo = []
for name in ORDER:
    _j = json.loads(Path(f"tools/story/{name}.json").read_text(encoding="utf-8")); shorts = _j.get("meta_shorts") or _j.get("shorts", [])   # meta_shorts: cut only for Facebook / Instagram, never uploaded to YouTube
    todo += [(name, k, sh) for k, sh in enumerate(shorts, 1) if f"{name}:{k}" not in done]
print("left in the queue:", len(todo), "- posting", min(N, len(todo)))
first = True
for name, k, (a, b, hook, topic) in todo[:N]:
    key = f"{name}:{k}"
    try:
        r = subprocess.run(["git", "fetch", "--depth", "1", "origin", f"story-{name}"], capture_output=True, text=True)
        show = subprocess.run(["git", "show", f"FETCH_HEAD:{name}.mp4"], capture_output=True) if r.returncode == 0 else None
        if not show or show.returncode or not show.stdout:
            print(key, "no master video, skipped"); done.add(key); continue
        master = Path(f"/tmp/{name}.mp4"); master.write_bytes(show.stdout)
        out = Path(f"/tmp/{name}_short{k}.mp4")
        env = dict(os.environ, META_ONLY="1", META_PAGE_TOKEN=os.environ.get("META_PAGE_TOKEN", "x"))
        subprocess.run([sys.executable, "tools/story/shorts_cut.py", str(master), name, str(a), str(b), hook, str(out)], check=True, env=env)
        clean = out.with_name(out.stem + "_meta.mp4")
        if not clean.exists():
            print(key, "clean copy was not made, skipped for now"); continue
        cap = (f"{hook}\n{topic}\n\nTNPSC Group 1, 2, 4 தேர்வுக்கு பயனுள்ளது.\n\n▶ முழு வீடியோக்கள் YouTube-ல: @tnpsc_bites")
        if not first: time.sleep(GAP)
        first = False
        res = meta_post.post(clean, cap, "short")
        print(key, res)
        if res.get("fb") or res.get("ig"):
            done.add(key)
    except Exception as e:
        print(key, "failed:", str(e)[:300])
done_f.write_text("\n".join(sorted(done)) + "\n")
