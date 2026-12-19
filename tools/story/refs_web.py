"""Reference pictures from ANY website (not only Wikipedia): the episode's thumb_gen {"sources": [page urls], "queries": [search words]} -> out/thumb/ref_web_*.jpg.
sources = pages I chose for this subject (og:image + main pictures); queries = Openverse image search (pictures from many websites, e.g. Flickr). Never raises."""
import io, json, os, re, sys, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36", "Accept-Language": "en"}
out = Path("out/thumb"); out.mkdir(parents=True, exist_ok=True)
g = json.loads(Path(f"tools/story/{os.environ['NAME']}.json").read_text(encoding="utf-8")).get("thumb_gen", {})
got = []
import time
WUA = {"User-Agent": "TNPSCBitesThumbBot/1.0 (https://github.com/PRAVEENM8692/Tnpsc-shorts-; educational channel thumbnails) python-urllib", "Accept": "*/*"}
def get(u, t=40):
    h = WUA if "wikimedia.org" in u or "wikipedia.org" in u else UA
    for k in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=t).read()
        except urllib.error.HTTPError as e:
            if e.code == 429 and k < 3: time.sleep(4 * (k + 1)); continue
            raise
STOP = {"the", "of", "in", "and", "a", "an", "india", "indian", "new", "building", "photo", "image"}
PERSON = re.compile(r"\b(shri|smt|sri|dr|president|prime minister|minister|chairs?|chairman|chairperson|addressing|address|meeting|inaugurat\w*|felicitat\w*|presented|portrait|speech|council|ceremony|interacts?|visit\w*|portrait|actor|actress|leader|governor|secretary|commissioner|mp|mla|celebrat\w*|winners?|awards?|ceo|vice|deputy|chief|shah|modi|kant|gandhi|nehru|singh|kumar|panagariya|ahluwalia|rajan|portrait|signing|launch\w*|handing|honou?r\w*|felicit\w*|cabinet|delegation)\b", re.I)
def relevant(q, title):
    if PERSON.search(title):
        return False   # no photos of real public figures (people), only buildings, places, objects, events without portraits
    ws = [w for w in re.findall(r"[a-z0-9]+", q.lower()) if w not in STOP and len(w) > 2]
    t = title.lower()
    return not ws or all(w in t for w in ws)
def keep(raw, label):
    try:
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        if im.width < 640 or im.height < 360:
            return False
        im.thumbnail((1280, 1280)); p = out / f"ref_web_{len(got)}.jpg"; im.save(p, quality=92); got.append(p); print("web ref", p.name, im.size, label[:110]); return True
    except Exception:
        return False
for page in g.get("sources", []):
    try:
        html = get(page).decode("utf-8", "ignore")
        cands = re.findall(r'<meta[^>]+(?:property|name)=["\'](?:og:image|twitter:image)["\'][^>]+content=["\']([^"\']+)', html) + re.findall(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+(?:property|name)=["\'](?:og:image|twitter:image)["\']', html)
        cands += [u for u in re.findall(r'<img[^>]+src=["\']([^"\']+)', html) if re.search(r"\.(jpe?g|png|webp)", u, re.I) and not re.search(r"logo|icon|sprite|avatar|banner|ads?/|pixel", u, re.I)]
        n = 0
        for u in dict.fromkeys(urllib.parse.urljoin(page, c) for c in cands):
            if n >= 1: break
            try:
                if keep(get(u), page + " <- " + u): n += 1
            except Exception: pass
        print("page", page, "->", n, "pictures")
    except Exception as e:
        print("page failed", page, repr(e)[:100])

# Wikipedia article lead pictures: the real building / place / object the article is about (best source for relevant photos)
def wiki(q):
    """Exact article title first (redirects followed), else ONLY the single top search hit; lead picture of that article."""
    try:
        base = {"action": "query", "format": "json", "prop": "pageimages", "piprop": "original", "redirects": 1}
        r = json.loads(get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(dict(base, titles=q))))
        pages = [p for p in r.get("query", {}).get("pages", {}).values() if (p.get("original") or {}).get("source")]
        if not pages:
            r = json.loads(get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(dict(base, generator="search", gsrsearch=q, gsrlimit=1))))
            pages = [p for p in r.get("query", {}).get("pages", {}).values() if (p.get("original") or {}).get("source")]
        n = 0
        for pg in pages[:1]:
            o = pg["original"]["source"]
            if re.search(r"\.(svg|gif)$", o, re.I) or re.search(r"logo|emblem|flag|seal", o, re.I) or PERSON.search(pg.get("title", "")): continue
            try:
                if keep(get(o), f"wikipedia '{q}' -> article {pg.get('title','')}"): n += 1
            except Exception: pass
        if n == 0:
            r2 = json.loads(get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", "redirects": 1, "titles": q, "generator": "images", "gimlimit": 40, "prop": "imageinfo", "iiprop": "url|size|mime", "iiurlwidth": 1280})))
            ims = sorted(r2.get("query", {}).get("pages", {}).values(), key=lambda p: -((p.get("imageinfo") or [{}])[0].get("width", 0)))
            for pg in ims:
                ii = (pg.get("imageinfo") or [{}])[0]; t = pg.get("title", "")
                if n >= 2 or not ii.get("url") or not str(ii.get("mime", "")).startswith("image/jpeg") or PERSON.search(t) or re.search(r"logo|emblem|flag|seal|map|signature|symbol|icon|commons-|wiki", t, re.I) or ii.get("width", 0) < 800: continue
                try:
                    if keep(get(ii.get("thumburl") or ii["url"]), f"wikipedia-article-image '{q}' {t}"): n += 1
                except Exception: pass
        print("wikipedia", q, "->", n, "pictures")
    except Exception as e:
        print("wikipedia failed", q, repr(e)[:100])
for q in g.get("queries", []):
    wiki(q)

# Explicit Commons categories (episode json thumb_gen.categories): real photos of the exact subject, people filtered by file name
def category(cat):
    try:
        r = json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", "generator": "categorymembers", "gcmtitle": cat, "gcmtype": "file", "gcmlimit": 30, "prop": "imageinfo", "iiprop": "url|size|mime", "iiurlwidth": 1280})))
        pages = sorted((r.get("query", {}).get("pages", {})).values(), key=lambda p: -((p.get("imageinfo") or [{}])[0].get("width", 0)))
        print("category", cat, "files:", [p.get("title") for p in pages][:12])
        n = 0
        for pg in pages:
            ii = (pg.get("imageinfo") or [{}])[0]; t = pg.get("title", "")
            if n >= 2 or PERSON.search(t) or not str(ii.get("mime", "")).startswith("image/jpeg") or ii.get("width", 0) < 800: continue
            try:
                if keep(get(ii.get("thumburl") or ii["url"]), f"category '{cat}' {t}"): n += 1
            except Exception: pass
        print("category", cat, "->", n, "pictures")
    except Exception as e:
        print("category failed", cat, repr(e)[:100])
for c in g.get("categories", []):
    category(c)

# Wikimedia Commons search (real photographs of the actual subject, usually large): up to 2 per query, biggest first
def commons(q):
    try:
        r = json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrsearch": q + " filetype:bitmap", "gsrlimit": 12, "prop": "imageinfo", "iiprop": "url|size|mime", "iiurlwidth": 1280})))
        pages = sorted((r.get("query", {}).get("pages", {})).values(), key=lambda p: -((p.get("imageinfo") or [{}])[0].get("width", 0)))
        n = 0
        for pg in pages:
            ii = (pg.get("imageinfo") or [{}])[0]
            if n >= 2 or not relevant(q, pg.get("title", "")) or not ii.get("url") or not str(ii.get("mime", "")).startswith("image/") or "svg" in ii.get("mime", ""): continue
            try:
                if keep(get(ii.get("thumburl") or ii["url"]), f"commons '{q}' {pg.get('title','')}"): n += 1
            except Exception: pass
        print("commons", q, "->", n, "pictures")
    except Exception as e:
        print("commons failed", q, repr(e)[:100])
for q in g.get("queries", []):
    commons(q)
for q in g.get("queries", []):
    try:
        r = json.loads(get("https://api.openverse.org/v1/images/?" + urllib.parse.urlencode({"q": q, "page_size": 10})))
        print("openverse", q, "results:", len(r.get("results", [])), str({k: v for k, v in r.items() if k != "results"})[:200])
        n = 0
        for it in r.get("results", []):
            if n >= 1: break
            if not relevant(q, it.get("title", "")): continue
            try:
                if (it.get("thumbnail") and keep(get(it["thumbnail"]), f"openverse thumb '{q}' {it.get('title','')}")) or keep(get(it["url"]), f"openverse '{q}' {it.get('source')} {it.get('title','')}"): n += 1
            except Exception: pass
        print("query", q, "->", n, "pictures")
    except Exception as e:
        print("query failed", q, repr(e)[:100], (e.read()[:300] if hasattr(e, "read") else ""))
print("web refs total:", len(got))
