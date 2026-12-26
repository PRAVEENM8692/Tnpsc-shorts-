# Daily Long-video thumbnail rules (Praveenkumar, standing, 2026-12-19)
- gemthumb.py rotates 12 different layouts by episode number automatically (thumb_gen.prompt = subject + exact headline only; set "layout_fixed": true only if the prompt already carries its own unique layout).
- refs_web.py fetches REAL photos (Wikimedia Commons + Openverse + chosen pages). Write SPECIFIC queries naming the real subject (building, person, place, event), 3 per episode. The photos are always the hero.
- Headline: controversial / curiosity-provoking yet true, with words people actually search (SEO), Tamil, big and short.
- Never repeat the left/right split with a crack. Never ask him again: this is automatic every day.
- Thumbnail STATEMENT (headline): controversial / shocking at first sight, short, Tamil, still true to the video; makes people click.
- Video TITLE: starts with the easy-to-search keyword people actually type (SEO), then a hook, then "| TNPSC <subject>", with 1-3 colourful emojis (💸 💉 🚀 🇮🇳 📈 ❤️ etc.). The title is NOT the same text as the thumbnail statement; they complete each other.
- Title language: Tamil, English or a Tamil+English mix, whichever searches best (his choice left to me). Prefer English search keywords where people search in English (Inflation, ISRO, Vaccine, Repo Rate).
- Queries: use the EXACT Wikipedia article title of the real subject (e.g. 'Yojana Bhavan', 'NITI Aayog', 'Chandrayaan-3'), so its lead photo is the right one.

## Script ending rule (26-12-2026, user request)
The build already appends an exam recap by itself (intro line + the 5 `exam_cards` + subscribe outro).
So the LAST script shot must NOT be a "remember for the exam" recap and must not repeat the card facts or ask for like/subscribe.
End the script on the story itself (last real shot), then let the pipeline add the 5 cards. Never repeat content to stretch time.
