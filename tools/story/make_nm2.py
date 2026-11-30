# Builds tools/story/nm2.json: Indian National Movement series, part 2 - the Revolt of 1857 (approved 2026-11-30, "ஸ்கிரிப்ட் ஓகே").
# Facts (Wikipedia, Indian Rebellion of 1857, checked 2026-11-30): cartridge rumour (cow and pig fat; belief mattered more than proof), Mangal Pandey 29.3.1857 Barrackpore (34th BNI),
# court-martial 6.4, hanged 8.4; 85 sepoys of 3rd Bengal Light Cavalry jailed 9.5, freed 10.5 Meerut; 11.5 Delhi, Bahadur Shah Zafar leader; Jhansi annexed 1853, Awadh 1856;
# Lakshmibai died 17.6.1858 Gwalior; Nana Sahib disappeared; Delhi siege ~1.7-21.9.1857; Zafar exiled to Burma; Gwalior 20.6.1858 ends main resistance; south largely passive;
# Government of India Act 1858 ends Company rule; Queen's proclamation 1.11.1858. 'Dalhousie' name not on that page - left out.
import json
C = {
 "SEP": "an Indian sepoy of 1857 in a red East India Company coat holding a rifle cartridge in his hand and looking at it with worry, a rifle at his side",
 "PAN": "Mangal Pandey, an Indian sepoy in a red coat at the Barrackpore parade ground, raising his musket in defiance, at dawn",
 "SEPS": "Indian sepoys in red coats breaking open the doors of a stone prison at night, torchlight, dramatic shadows",
 "BAH": "the aged Mughal Emperor Bahadur Shah Zafar, a thin old man in a white turban and a robe, seated on a simple throne in the Red Fort, looking tired and surprised",
 "RAN": "Rani Lakshmibai of Jhansi, a brave young Indian queen in a white warrior dress and turban, on a galloping horse with a sword",
 "NANA": "Nana Sahib, an Indian prince in a rich turban and a coat, standing on the bank of the Ganga at dusk, looking into the distance",
 "FORT": "the Red Fort of Delhi with its high red sandstone walls, seen under a stormy sky",
}
G = [
("curious and quick, the hook",
 [("பகுதி 1-ல ஒரு விதை விழுந்துச்சுன்னு சொன்னோம். வேலூர் கலகம், 1806. அந்த விதை முளைச்சது 51 வருஷம் கழிச்சு, 1857-ல. இந்த முறை நெருப்பு பத்தினது ஒரு தோட்டா.", "{SEP}, the cartridge glowing like a small fire in his hand, deep dark background.", "ஒரு தோட்டா, ஒரு பேரரசு!", ""),
  ("புது என்ஃபீல்டு துப்பாக்கி. அதோட தோட்டாவை பல்லால கடிச்சுத்தான் திறக்கணும். அந்தத் தோட்டாவுல பசு, பன்றிக் கொழுப்பு தடவியிருக்குன்னு சிப்பாய்களுக்குள்ள வதந்தி பரவுச்சு.", "A close view of a sepoy about to bite a rifle cartridge and stopping, horror on his face, torch light.", "தோட்டாவின் வதந்தி", ""),
  ("இந்துக்களுக்கும் முஸ்லிம்களுக்கும் ரெண்டு பேருக்குமே இது மத அவமானம். வரலாற்றாசிரியர்கள் சொல்றாங்க, கொழுப்பு உண்மையிலேயே தடவினாங்களான்னு உறுதியில்ல. ஆனா அந்த நம்பிக்கைதான் பெரிய நெருப்பு ஆச்சு.", "{SEP}, a Hindu and a Muslim sepoy standing side by side, both refusing the cartridge, tense light.", "ஒரே அவமானம்", "")]),
("tense, the first spark and the uprising",
 [("1857 மார்ச் 29. பாரக்பூர். 34-வது பெங்கால் காலாட்படை சிப்பாய் மங்கள் பாண்டே பிரிட்டிஷ் அதிகாரிகள் மேல சுட்டார். ஏப்ரல் 6 அன்று நீதிமன்ற விசாரணை, ஏப்ரல் 8 அன்று தூக்கு.", "{PAN}", "மங்கள் பாண்டே", ""),
  ("மே 9. மீரட்ல 85 குதிரைப்படை சிப்பாய்கள் தோட்டாவை மறுத்ததால சிறை. மே 10, மற்ற சிப்பாய்கள் எழுந்து அவங்களை விடுவிச்சாங்க. கலகம் வெடிச்சது!", "{SEPS}", "மீரட், 10 மே", ""),
  ("மே 11. மீரட்டிலிருந்து சிப்பாய்கள் டெல்லிக்குப் போய் முதியவரான முகலாயப் பேரரசர் இரண்டாம் பகதூர் ஷா ஜஃபரை நாட்டோட தலைவரா அறிவிச்சாங்க.", "{BAH}, sepoys kneeling before him in the courtyard of the {FORT}.", "பகதூர் ஷா ஜஃபர்", ""),
  ("ஒரு நாள்ல சிப்பாய் கலகம், ஒரு பேரரசைக் காக்கும் போர் ஆச்சு.", "{FORT}, a green flag rising on the wall at dawn, smoke in the distance.", "டெல்லி, 11 மே", "")]),
("steady, why kings joined too",
 [("சிப்பாய்கள் மட்டும் இல்ல. அரசர்களுக்கும் கோபம் இருந்தது. வாரிசு இல்லன்னா ராஜ்ஜியம் கம்பெனிக்கே என்ற கொள்கை. ஜான்சி 1853-ல பறிக்கப்பட்டது. அவத் 1856-ல.", "A stack of royal seals and a map of India with two kingdoms being crossed out in red ink, a British clerk's hand holding the pen.", "வாரிசு இழப்புக் கொள்கை", ""),
  ("ஜான்சி ராணி லட்சுமிபாய் தத்துப் பிள்ளைக்கு உரிமை கேட்டும் மறுக்கப்பட்டது. நானா சாகிப் கான்பூர்ல கிளர்ச்சியை நடத்தினார்.", "{RAN}", "ஜான்சி ராணி", "")]),
("dramatic, the fall",
 [("டெல்லி போர் இரண்டாகப் பிரிஞ்சது. கம்பெனிப் படை ஜூலை 1 முதல் செப்டம்பர் 21 வரை டெல்லியை முற்றுகையிட்டு, செப்டம்பர் கடைசியில மீட்டுச்சு. பகதூர் ஷா பிடிக்கப்பட்டு பர்மாவுக்கு நாடு கடத்தப்பட்டார்.", "{FORT}, British soldiers storming through a broken gate in smoke, red evening light.", "டெல்லி முற்றுகை", ""),
  ("1858 ஜூன் 17, குவாலியர் போர்ல ராணி லட்சுமிபாய் மரணம். ஜூன் 20, குவாலியர்ல கிளர்ச்சியாளர்கள் தோல்வி. தாந்தியா தோப்பே கான்பூரை மீட்கப் போராடினார், தோத்தார்.", "{RAN}, fallen but still holding her sword, golden dusk sky above the battlefield.", "ராணி லட்சுமிபாய்", ""),
  ("நானா சாகிப் என்ன ஆனார்னு இன்னைக்கும் யாருக்கும் தெரியாது.", "{NANA}, a mist rising behind him, his figure fading into the mist.", "நானா சாகிப் மாயம்", "")]),
("thoughtful, the south and the result",
 [("தெற்கு என்ன செஞ்சது? பெரும்பாலும் அமைதியா இருந்தது. நிஜாம், மைசூர் அரச குடும்பங்கள் போன்ற பகுதிகள் கம்பெனி நேரடி ஆட்சியில இல்ல. இங்க வேலூர் கலகம் ஏற்கனவே நடந்து அடக்கப்பட்டிருந்தது.", "A map of India, the north glowing red and the south dark and quiet, a lonely lamp at Vellore Fort.", "தெற்கு அமைதி", ""),
  ("புரட்சி தோத்துச்சு. ஆனா அதுக்குப் பிறகு எல்லாம் மாறிச்சு. 1858-ல இந்திய அரசாங்கச் சட்டம். கம்பெனி ஆட்சி முடிவுக்கு வந்தது. இந்தியா நேரடியா பிரிட்டிஷ் அரசாங்கம் கீழ போச்சு.", "A large old company ledger being closed and a royal crown being placed above a map of India, solemn light.", "கம்பெனி ஆட்சி முடிவு", ""),
  ("1858 நவம்பர் 1, விக்டோரியா ராணி அறிவிப்பு. இந்தியர்களுக்கும் மற்ற குடிமக்களுக்கு இணையான உரிமை என்று வாக்குறுதி.", "A proclamation scroll being read aloud in a grand hall to a crowd, warm golden light.", "ராணி அறிவிப்பு", ""),
  ("ஆயுதத்தால வென்றவங்க யாரும் இல்ல. ஆனா ஒரு கேள்வி எழுந்துச்சு. இனி எப்படிப் போராடணும்? படிச்சவங்க, வழக்கறிஞர்கள், பத்திரிகையாளர்கள் ஒரு புது வழியைத் தேடினாங்க. அடுத்த பகுதியில, காங்கிரஸ் உருவான கதை.", "A small group of educated Indians in coats and turbans debating around a table with newspapers and law books, a lamp at night.", "அடுத்த பகுதி", "")]),
("calm, the close",
 [("தேர்வுக்கு நினைவு வச்சுக்கோங்க. மங்கள் பாண்டே, 29 மார்ச் 1857. மீரட், 10 மே. டெல்லி, 11 மே, பகதூர் ஷா ஜஃபர். ராணி லட்சுமிபாய், 17 ஜூன் 1858. இந்திய அரசாங்கச் சட்டம், 1858. ராணி அறிவிப்பு, 1 நவம்பர் 1858. சேனலை subscribe பண்ணுங்க.", "A glowing chalk-style notice with five short golden tags beside the Red Fort, a lit lamp, warm light.", "தேர்வு குறிப்பு", "")]),
]
out, scenes, n = [], [], 0
for feel, shots in G:
    scenes.append((n + 1, feel))
    for nar, scene, text, anim in shots:
        n += 1
        for k, v in sorted(C.items(), key=lambda kv: -len(kv[0])):
            scene = scene.replace("{" + k + "}", v)
        shot = {"n": n, "nar": nar, "scene": scene, "text": "" if anim else text}
        if anim:
            shot["anim"] = anim
        out.append(shot)
def first(prefix):
    return next(s["n"] for s in out if s["nar"].startswith(prefix))
thumb = [first("பகுதி 1-ல"), first("1857 மார்ச்"), first("மே 11")]
json.dump({"title": "ஒரு வதந்தியால் வெடிச்ச புரட்சி! 1857 – தேசிய இயக்கம் பகுதி 2", "shots": out, "scenes": scenes, "anims": {}, "thumb": thumb,
           "shorts": [[first("புது என்ஃபீல்டு"), first("இந்துக்களுக்கும்"), "ஒரு தோட்டாவின் வதந்தி!", "1857 புரட்சி காரணம்"],
                      [first("மே 9."), first("ஒரு நாள்ல"), "மீரட்டிலிருந்து டெல்லிக்கு ஒரே நாள்!", "1857 புரட்சி வெடிச்சது"],
                      [first("ஜான்சி ராணி"), first("நானா சாகிப் என்ன"), "மாயமான நானா சாகிப்!", "ராணி லட்சுமிபாய்"]],
           "exam_cards": [
             "மங்கள் பாண்டே: 29.3.1857 பாரக்பூர், 34-வது பெங்கால் காலாட்படை; தூக்கு 8.4.1857.",
             "மீரட்: 10.5.1857 சிப்பாய்கள் எழுச்சி (85 குதிரைப்படை சிப்பாய்கள் சிறை); டெல்லி 11.5.1857; தலைவர் இரண்டாம் பகதூர் ஷா ஜஃபர்.",
             "வாரிசு இழப்புக் கொள்கை: ஜான்சி 1853; அவத் 1856. நானா சாகிப் (கான்பூர்), தாந்தியா தோப்பே.",
             "ராணி லட்சுமிபாய் மரணம்: 17.6.1858 குவாலியர் போர். குவாலியர் தோல்வி 20.6.1858. டெல்லி மீட்பு: செப்டம்பர் 1857.",
             "இந்திய அரசாங்கச் சட்டம் 1858: கம்பெனி ஆட்சி முடிவு. விக்டோரியா ராணி அறிக்கை: 1.11.1858."]},
          open("tools/story/nm2.json", "w"), ensure_ascii=False, indent=1)
print(n, "shots", sum(len(s["nar"]) for s in out), "chars; thumb", thumb)
