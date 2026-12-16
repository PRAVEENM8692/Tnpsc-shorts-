# d901: one-off special (owner request 2026-12-16 21:08): "Avengers: Doomsday - what could the story be" (pre-release facts + clearly marked theories).
# Facts only from official marketing as summarised on the Doomsday Wikipedia page (read 2026-12-16): three universes converge to face Doctor Doom as the multiverse collapses, set 14 months after Thunderbolts*,
# Russo brothers, RDJ as Doom (not an alternate Tony Stark), Chris Evans returns, Fantastic Four (Earth-828), X-Men (Earth-10005), Loki God of Stories, release 18 Dec 2026 (UK 16 Dec), Secret Wars 17 Dec 2027.
# NO Marvel character is drawn: pictures use original, generic cosmic/silhouette scenes; names appear only in text/voice.
import json
G = [
("gripping, the hook",
 [("இன்னும் ரெண்டு நாள்ல அவெஞ்சர்ஸ் டூம்ஸ்டே வருது. கதை என்ன? மார்வெல் வெளிப்படையா சொன்னது கொஞ்சம்தான். ஆனா அதை வெச்சு ஒரு பெரிய கதையை கணிக்க முடியும். இந்த வீடியோவுல உறுதியான தகவல்கள் எது, என்னோட யூகம் எது, ரெண்டையும் பிரிச்சு சொல்றேன்.",
   "A huge dark cosmic sky cracking like broken glass, glowing golden light pouring through the cracks, tiny silhouettes of people far below looking up, epic cinematic poster mood.", "கதை என்ன? உறுதி vs யூகம்", "")]),
("clear, what is confirmed",
 [("முதல்ல உறுதியான விஷயம். மூணு வெவ்வேறு உலகங்கள்ல இருக்கற வீரர்கள் ஒண்ணா சேர்ந்து, மல்டிவெர்ஸ் சிதையும்போது டாக்டர் டூமை எதிர்க்கறாங்க. இது தண்டர்போல்ட்ஸ் படத்துக்கு பதினான்கு மாசம் கழிச்சு நடக்குது. இயக்குநர்கள் ரூசோ சகோதரர்கள்.",
   "Three glowing round portals side by side in a dark void, one golden, one blue, one red, each showing a different tiny city skyline inside, clean epic composition.", "3 உலகங்கள் + மல்டிவெர்ஸ் சிதைவு", ""),
  ("அந்த மூணு உலகங்கள்: நம்ம அவெஞ்சர்ஸ், வகாண்டா மற்றும் புது அவெஞ்சர்ஸ் உலகம். ரெண்டாவது ஃபென்டாஸ்டிக் ஃபோர் உலகம். மூணாவது எக்ஸ்மென் உலகம். அதுல பேராசிரியர் எக்ஸா பேட்ரிக் ஸ்டூவர்ட்டும், மேக்னெட்டோவா இயன் மெக்கெல்லனும் வர்றாங்கன்னு சொல்றாங்க.",
   "Three groups of anonymous silhouettes standing on three separate floating rock islands in space, each group lit by a different colour, no faces, no costumes, epic scale.", "அவெஞ்சர்ஸ் | ஃபென்டாஸ்டிக் ஃபோர் | எக்ஸ்மென்", "")]),
("dramatic, Doom",
 [("இப்போ வில்லன். டாக்டர் டூமா நடிக்கறவர் ராபர்ட் டவுனி ஜூனியர். அதே நடிகர், அயர்ன் மேனா இருந்தவர். ஆனா இது ஆல்டர்நேட் டோனி ஸ்டார்க் இல்ல. விக்டர் வான் டூம், லாட்வேரியா நாட்டோட அரசன், மந்திரவாதியும்கூட. இதை மார்வெலே தெளிவா சொல்லுது.",
   "A lone tall silhouette in a long dark hooded robe sitting on a stone throne in a huge dark gothic castle hall, a faint green glow far behind, no face visible, ominous and cinematic.", "டூம் = டோனி இல்லை", ""),
  ("யூகம் ஒண்ணு. சமீபத்திய படங்களோட கடைசி காட்சிகள்ல டூம் சில சக்தி வாய்ந்த மனிதர்களை தன் பக்கம் சேர்க்கற மாதிரி காட்டுனாங்கன்னு ரசிகர்கள் சொல்றாங்க. அப்படின்னா டூம் வெறும் அழிக்க வரல, மல்டிவெர்சை தன் வழியில காப்பாத்த நினைக்கறவன். அதனாலதான் அவன் ரொம்ப ஆபத்தானவன்.",
   "A dark shadowy figure gathering glowing orbs of light from different silhouettes, each orb floating towards the figure's raised hand, dramatic dark fantasy style, no faces.", "யூகம்: காப்பாற்ற நினைக்கும் வில்லன்?", "")]),
("hopeful, the heroes",
 [("ஹீரோக்கள் பக்கம்: கிறிஸ் எவன்ஸ் ஸ்டீவ் ரோஜர்ஸா திரும்பி வர்றார். தோர், லோகி, ஷூரி, பக்கி எல்லாரும் இருக்காங்க. லோகி இப்போ கதைகளோட கடவுள்னு மல்டிவெர்ஸ் முடிவுல இருக்கறவர். அதனால லோகி ஏதாவது பெரிய திருப்பத்தோட வருவார்னு எதிர்பார்க்கலாம். இது யூகம்.",
   "A huge ancient clock-tower library at the edge of time, endless glowing book-like pages floating in a golden void, a single small silhouette walking on a bridge of light, no face.", "லோகி: கதைகளின் கடவுள்?", ""),
  ("நிறைய படங்கள்ல இருந்த பழைய கதைகள்கூட இங்க இணையும். அதனாலதான் இது அவெஞ்சர்ஸ் படம் மட்டும் இல்ல, மார்வெல் பல வருஷமா கட்டிக்கிட்டிருக்கற மல்டிவெர்ஸ் கதையோட பெரிய கட்டம்.",
   "A wide epic panorama of many different glowing worlds and star-bridges connected like a web across the cosmos, vibrant colours, cinematic.", "பல வருஷ கதையின் உச்சம்", "")]),
("tense, universes collide",
 [("மல்டிவெர்ஸ் சிதையுதுன்னா என்ன அர்த்தம்? காமிக்ஸ்ல இதை இன்கர்ஷன்னு சொல்வாங்க. ஒரு உலகம் இன்னொரு உலகத்தோட மோதி ரெண்டும் அழியும் ஆபத்து. படத்துல அந்த வார்த்தை உறுதி செய்யப்படலை. ஆனா மூணு உலகம் ஒரே இடத்துல சந்திக்கறதே அந்த ஆபத்தைத்தான் காட்டுது. இது யூகம்.",
   "Two giant planets-sized glowing worlds slowly crashing into each other in space with a blinding white shockwave between them, debris and cracks, epic cinematic.", "உலகங்கள் மோதினால்?", ""),
  ("மார்வெலோட விளம்பரங்கள்ல ஒரு கவுண்ட்டவுன் கடிகாரம் காட்டுறாங்க. அது எதுக்குன்னு சொல்லல. நேரம் முடியறதுக்குள்ள ஹீரோக்கள் ஏதோ ஒண்ணை செய்யணும்ங்கற மாதிரி தெரியுது. ஆனா இதுவும் இன்னும் உறுதி இல்ல.",
   "A giant glowing countdown clock made of golden light floating in a dark stormy sky above a dark city, the clock hands nearly at the end, dramatic.", "கவுண்ட்டவுன் கடிகாரம்", "")]),
("calm and thoughtful, what comes after",
 [("அடுத்த படம் அவெஞ்சர்ஸ் சீக்ரெட் வார்ஸ், 2027 டிசம்பர் 17. காமிக்ஸ்ல சீக்ரெட் வார்ஸ்ல உலகங்கள் ஒண்ணாகி ஒரு புது உலகம் உருவாகும். அதனால டூம்ஸ்டே கதையோட முடிவு, ஹீரோக்கள் முழுசா ஜெயிக்கறதா இல்லாம, ஒரு பெரிய இழப்போட சீக்ரெட் வார்ஸுக்கு வழி விடலாம்னு ரசிகர்கள் கணிக்கறாங்க.",
   "A shattered world rebuilt into one new strange patchwork planet made of pieces of many different worlds floating together in space, golden sunrise on it, hopeful and epic.", "சீக்ரெட் வார்ஸ்: டிசம்பர் 17, 2027", ""),
  ("இன்னொரு விஷயம். டெட்பூல், வால்வரின், ஸ்பைடர்மேன் போன்றவங்க வருவாங்களான்னு ரசிகர்கள் பேசறாங்க. இவை எல்லாம் வதந்திதான், மார்வெல் எதையும் உறுதி செய்யல. அதனால நம்பி ஏமாறாதீங்க.",
   "A big glowing question mark made of cosmic dust in a dark space with a few blurred mysterious silhouettes behind it, no faces, mystery mood.", "இவை வதந்தி மட்டும்!", "")]),
("warm, the close",
 [("சுருக்கமா: உறுதி, மூணு உலகம் டாக்டர் டூமை எதிர்க்கும். டூமா ராபர்ட் டவுனி ஜூனியர், அவர் டோனி இல்ல. யூகம், டூம் மல்டிவெர்சை காப்பாத்த நினைக்கறவன், ஹீரோக்கள் ஒரு பெரிய இழப்பை சந்திக்கலாம், சீக்ரெட் வார்ஸுக்கு வழி. படம் பார்த்த பிறகு எது சரி, எது தப்புன்னு நாளைக்கு ஒப்பிடலாம். நீங்க என்ன நினைக்கறீங்க? கமெண்ட்ல சொல்லுங்க, லைக் பண்ணுங்க, சப்ஸ்கிரைப் பண்ணுங்க.",
   "A calm cosmic horizon at the edge of space with a golden sunrise glowing over cracked planets, three small silhouettes standing together looking at it, hopeful.", "உறுதி vs யூகம் | கமெண்ட்ல சொல்லுங்க", "")]),
]
out, scenes, n = [], [], 0
for feel, shots in G:
    scenes.append((n + 1, feel))
    for nar, scene, text, anim in shots:
        n += 1
        out.append({"n": n, "nar": nar, "scene": scene, "text": text})
META = {
 "title": "Avengers Doomsday கதை என்ன? Story Theory in Tamil | Doctor Doom, Multiverse, Secret Wars",
 "thumb_big": "டூம்ஸ்டே கதை இதுதானா?", "thumb_sub": "Avengers Doomsday | Tamil",
 "playlist": "Avengers Doomsday Tamil",
 "tags": ["Avengers Doomsday", "Avengers Doomsday Tamil", "Avengers Doomsday story", "Avengers Doomsday theory", "Doctor Doom", "Robert Downey Jr Doctor Doom", "Marvel multiverse", "Secret Wars", "MCU Tamil", "Marvel Tamil", "Doomsday explained in Tamil", "அவெஞ்சர்ஸ் டூம்ஸ்டே", "மார்வெல் தமிழ்", "Fantastic Four", "X-Men"],
 "desc": """அவெஞ்சர்ஸ் டூம்ஸ்டே கதை என்னவாக இருக்கலாம்? படம் வெளியாகும் முன் உறுதியான தகவல்களையும் எங்கள் யூகங்களையும் பிரித்து சொல்கிறோம்.

உறுதியான தகவல்: மூன்று உலகங்களின் ஹீரோக்கள் மல்டிவெர்ஸ் சிதையும்போது டாக்டர் டூமை எதிர்க்கிறார்கள்; இயக்கம் ரூசோ சகோதரர்கள்; டூமாக ராபர்ட் டவுனி ஜூனியர்; அடுத்த படம் சீக்ரெட் வார்ஸ் (17 டிசம்பர் 2027).
யூகம்: டூமின் நோக்கம், லோகியின் பங்கு, இன்கர்ஷன், முடிவு. வதந்திகள் எதுவும் உறுதி செய்யப்படவில்லை.

குறிப்பு: இது ரசிகர் யூக வீடியோ; படத்தின் காட்சிகள் எதுவும் பயன்படுத்தப்படவில்லை. இந்த வீடியோவின் படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை.

#AvengersDoomsday #DoctorDoom #MarvelTamil #MCUTamil"""}
json.dump({"title": META["title"], "meta": META, "shots": out, "scenes": scenes, "anims": {}, "thumb": [1, 3, 5], "shorts": [],
           "thumb_gen": {"titles": [], "picks": [], "prompt": "Create a YouTube thumbnail, 16:9, high click-through, cinematic. A cracked cosmic sky splitting like glass with golden light, three glowing portals (gold, blue, red) at the bottom, a tall anonymous dark hooded silhouette on a throne in the centre with a faint green glow behind, no real or fictional character faces. Big bold outlined yellow Tamil headline exactly: டூம்ஸ்டே கதை இதுதானா? and a small red tag: Avengers Doomsday | யூகம்"},
           "exam_cards": []}, open("tools/story/d901.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(n, "shots", sum(len(s["nar"]) for s in out), "chars ->", round(sum(len(s["nar"]) for s in out) * 0.1116), "s")
