"""Tamil + English caption tracks for the Long story videos (owner 2026-12-19: captions on every new video).
Timing comes from the build (out/story/<name>_timing.json: one [narration, start, seconds] per shot, kept on the
story-<name> branch). Videos built before that file existed get a timing worked out from the narration length.
Each shot is split into sentence cues; the English track is a translation of the same cues, so both stay in step.
Never fails the upload: any error is logged and the video stays as it is."""
import json
import re

import pipeline as P

GAP = 0.35   # the pause build.py puts between voice parts


def spoken_shots(data):
    """Every narrated line in the order it is spoken (same order as build.py: shots, then the exam-note cards)."""
    nars = [s["nar"] for s in data["shots"] if s.get("nar")]
    cards = data.get("exam_cards") or []
    if cards:
        nars.append("TNPSC-க்குப் படிப்பவர்கள் இந்த ஐந்தையும் குறித்துக்கொள்ளுங்கள்.")
        nars += cards
        nars.append("அடுத்த பகுதியைத் தவறவிடாமல் இருக்க TNPSC Bites சேனலை subscribe செய்யுங்கள்.")
    return nars


def weight(text):
    t = P.tts_text(text)
    return len(re.sub(r"[\s.,?]", "", t)) + 5 * len(re.findall(r"[.?]", t)) + 1


def estimate_timing(nars, total):
    """No timing file: share the whole length by narration weight (used only for videos built before 19 Dec 2026)."""
    ws = [weight(n) for n in nars]
    speak = max(total - GAP * len(nars), 1.0)
    out, t = [], 0.0
    for n, w in zip(nars, ws):
        d = speak * w / sum(ws)
        out.append([n, t, d])
        t += d + GAP
    return out


def sentences(text):
    parts = [p.strip() for p in re.split(r"(?<=[.?!;])\s+", text.strip()) if p.strip()]
    out = []
    for p in parts:   # a very long sentence is cut at a comma so a cue stays readable (about two lines)
        while len(p) > 90 and "," in p[20:-10]:
            cut = p.find(",", len(p) // 2 - 15)
            if cut < 0 or cut > len(p) - 10:
                cut = p.rfind(",", 0, len(p) - 10)
            out.append(p[:cut + 1].strip())
            p = p[cut + 1:].strip()
        out.append(p)
    return out


def cues(timing):
    """[(start, end, text)] at sentence level."""
    res = []
    for nar, t0, dur in timing:
        ss = sentences(nar)
        ws = [weight(s) for s in ss]
        t = t0
        for s, w in zip(ss, ws):
            d = dur * w / sum(ws)
            res.append((t, t + max(d - 0.05, 0.6), s))
            t += d
    return res


def _ts(x):
    ms = int(round(x * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def srt(cs, texts=None):
    texts = texts or [c[2] for c in cs]
    return "".join(f"{i}\n{_ts(a)} --> {_ts(b)}\n{t}\n\n" for i, ((a, b, _), t) in enumerate(zip(cs, texts), 1))


def translate(texts):
    """Tamil cues -> English, same count, in chunks of 12 (lines are numbered so none goes missing; each chunk is tried
    up to 3 times). None if it cannot be done cleanly."""
    out = []
    for i in range(0, len(texts), 12):
        chunk = texts[i:i + 12]
        src = {str(k): t for k, t in enumerate(chunk, 1)}
        en = None
        for _ in range(3):
            prompt = ("Translate each numbered Tamil subtitle line into clear, natural English for YouTube subtitles. "
                      "Keep names, dates and numbers exact. Translate EVERY number separately, never merge or skip lines. "
                      'Answer only JSON with the same keys: {"1": "...", "2": "...", ...}\n\n' + json.dumps(src, ensure_ascii=False))
            d = P.llm_json(prompt, temperature=0.2) or {}
            d = d.get("en", d) if isinstance(d.get("en"), dict) else d
            got = [d.get(k) for k in src]
            if all(isinstance(x, str) and x.strip() for x in got):
                en = [x.strip() for x in got]
                break
        if not en:
            P.log(f"captions: English translation failed for lines {i + 1}-{i + len(chunk)}; English track skipped")
            return None
        out += en
    return out


def add_tracks(yt, vid, data, timing_json, total, workdir):
    """Uploads the Tamil and English caption tracks to video vid. Returns the languages added."""
    from googleapiclient.http import MediaFileUpload
    nars = spoken_shots(data)
    timing = None
    if timing_json:
        try:
            timing = json.loads(timing_json)
        except ValueError:
            timing = None
    if not timing or len(timing) != len(nars):
        P.log("captions: no build timing for this video, working it out from the narration length")
        timing = estimate_timing(nars, total)
    cs = cues(timing)
    tracks = [("ta", "தமிழ்", srt(cs))]
    en = translate([c[2] for c in cs])
    if en:
        tracks.append(("en", "English", srt(cs, en)))
    have = {i["snippet"]["language"]: i["id"] for i in yt.captions().list(part="snippet", videoId=vid).execute().get("items", [])
            if i["snippet"].get("trackKind") != "asr"}
    done = []
    for lang, name, body in tracks:
        f = workdir / f"cap_{lang}.srt"
        f.write_text(body, encoding="utf-8")
        media = MediaFileUpload(str(f), mimetype="application/octet-stream")
        if lang in have:   # run again on the same video: replace the track instead of adding a second one
            yt.captions().update(part="id", body={"id": have[lang]}, media_body=media).execute()
        else:
            yt.captions().insert(part="snippet", body={"snippet": {"videoId": vid, "language": lang, "name": name, "isDraft": False}},
                                 media_body=media).execute()
        done.append(lang)
    P.log(f"captions added to {vid}: {', '.join(done)} ({len(cs)} lines)")
    return done
