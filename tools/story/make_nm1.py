# Builds tools/story/nm1.json: Indian National Movement series, part 1 - Vellore Mutiny 1806 (approved 2026-11-29, "Okay" after the short script).
# Facts (checked 2026-11-29): Vellore Mutiny 10.7.1806 (Wikipedia: dress rules Nov 1805, flogging/dismissal of two sepoys May 1806, wedding 9 July, ~2 hours after midnight,
# 14 officers + 115 men of 69th Regiment killed incl. Col. Fancourt, Mysore flag at dawn, Gillespie from Arcot, ~100 sepoys shot in palace, ~350 rebels killed,
# 3 Madras battalions disbanded, dress orders cancelled, Cradock and Bentinck recalled); Puli Thevar 1755 (Heron + Mahfuz Khan repulsed), Kattabomman hanged Kayathar 17.10.1799,
# Carnatic Treaty 31.7.1801, Poligar system abolished (GKToday). Style: true history as a story, only interesting facts, short.
import json
C = {
 "SEP": "an Indian sepoy of 1806 in a red East India Company coat, holding his turban in his hands and looking at a new round leather hat, worried and proud",
 "SEPS": "a group of Indian sepoys in red East India Company coats gathered at night inside an old fort courtyard, whispering, torchlight on their faces",
 "OFF": "a stern British East India Company colonel in a red coat in front of the Vellore Fort gate, early nineteenth century",
 "POL": "Puli Thevar, a Tamil chieftain with a thick moustache, a turban and a sword, standing in front of his fort, brave and proud",
 "KAT": "Veerapandiya Kattabomman, a proud Tamil chieftain with a moustache and a turban, standing at a gallows tree at dawn",
 "FORT": "the Vellore Fort with its wide moat and high stone walls, seen at night under a full moon",
}
G = [
("curious and bold, the surprising start",
 [("1857 புரட்சியைத்தான் முதல் சுதந்திரப் போர்னு படிச்சிருப்போம். ஆனா அதுக்கு 51 வருஷம் முன்னாடியே, தமிழ்நாட்டுல ஒரு கோட்டையில சிப்பாய்கள் வெடிச்சாங்க.", "{FORT}, a glowing number 1806 over the fort, dramatic blue sky.", "1857-க்கு 51 வருஷம் முன்பே!", ""),
  ("அதுவும் ஒரு தலைப்பாகைக்காக! அந்தக் கதையைப் பார்க்கலாம். இந்திய தேசிய இயக்கம், பகுதி 1.", "{SEP}, a glowing turban floating in the air between him and a round leather hat, deep blue background.", "தலைப்பாகைக்காக ஒரு புரட்சி", "")]),
("steady, what happened in the south before",
 [("அதுக்கு முன்னாடி தெற்குல என்ன நடந்துச்சு? பூலித்தேவன் 1755-லயே கம்பெனிப் படையை விரட்டி அடிச்சார்.", "{POL}, a retreating colonial army in the distance, golden dusk light.", "பூலித்தேவன் 1755", ""),
  ("1799-ல கட்டபொம்மன் கயத்தாறுல தூக்குல தொங்கினார். 1801-ல பாளையக்காரர் முறையே ஒழிஞ்சது. தெற்கு அடங்கிடுச்சுன்னு கம்பெனி நினைச்சுச்சு.", "{KAT}, a broken sword on the ground, a grey sad dawn, a long shadow.", "கட்டபொம்மன் 1799", "")]),
("tense, the fire inside the fort",
 [("ஆனா வேலூர் கோட்டைக்குள்ள ஒரு புது நெருப்பு உருவாகிட்டிருந்தது. அங்கே திப்பு சுல்தானோட குடும்பம் சிறையில. சுத்தி கம்பெனியோட இந்திய சிப்பாய்கள்.", "{FORT}, a lit palace window inside the walls and sepoy guards patrolling the ramparts.", "வேலூர் கோட்டை", ""),
  ("1805 நவம்பர், கம்பெனி புது உடை விதிகளைக் கொண்டு வந்துச்சு. இந்துக்கள் நெற்றியில சின்னம் வைக்கக் கூடாது. முஸ்லிம்கள் தாடியை எடுக்கணும். தலைப்பாகைக்குப் பதிலா தோல் பட்டை வச்ச வட்டத் தொப்பி.", "{OFF}, reading out a paper order to rows of sepoys, a round leather hat in his hand, the sepoys silent and unhappy.", "புது உடை விதிகள்", ""),
  ("சிப்பாய்களுக்கு இது வெறும் உடை இல்ல. அவங்க மதம், அவங்க அடையாளம்.", "{SEP}, holding his turban to his chest, a warm golden glow around it.", "அடையாளம்", ""),
  ("1806 மே மாசம் சிலர் எதிர்த்தாங்க. தண்டனை, சாட்டையடி, வேலை நீக்கம். கோபம் உள்ளுக்குள்ள கொதிச்சுது.", "{SEPS}, a flogging post in the background, angry and tight faces.", "சாட்டையடி", "")]),
("dramatic, the night of 10 July",
 [("ஜூலை 9, திப்புவோட குடும்பத்துல ஒரு திருமணம். கோட்டையில கூட்டம், கொண்டாட்டம். அந்த இரவையே சிப்பாய்கள் தேர்ந்தெடுத்தாங்க.", "A grand wedding night inside a fort palace with lamps and garlands, and a group of sepoys watching from a dark corner.", "திருமண இரவு", ""),
  ("ஜூலை 10, நள்ளிரவுக்கு 2 மணி நேரம் கழிச்சு. கோட்டையே அதிர்ந்தது. கம்பெனியோட பிரிட்டிஷ் படைப்பிரிவு தாக்கப்பட்டது. கோட்டைத் தளபதி கர்னல் ஃபான்கோர்ட் உட்பட சுமார் 130 பிரிட்டிஷ் அதிகாரிகள், வீரர்கள் உயிரிழந்தாங்க.", "{SEPS} rushing across the fort courtyard with muskets, fire and smoke, dramatic red night light.", "வேலூர் கலகம்!", ""),
  ("விடியும்போது கோட்டையில மைசூர் கொடி பறந்துச்சு!", "A tiger-striped flag rising on the fort wall at sunrise, sepoys cheering below, golden light.", "மைசூர் கொடி", "")]),
("tense then thoughtful, the aftermath",
 [("ஆனா அந்தக் கொடி நீடிக்கல. ஆற்காட்டிலிருந்து கேப்டன் கில்லெஸ்பி படையோட வந்து கோட்டையை மீட்டார். சுமார் 350 சிப்பாய்கள் கொல்லப்பட்டாங்க. அப்புறம் தூக்கு, நாடு கடத்தல்.", "A British cavalry officer on a horse leading soldiers through the fort gate at dawn, smoke and grey light.", "கில்லெஸ்பி மீட்டார்", ""),
  ("ஆனா கம்பெனி கடைசியில பயந்துச்சு. உடை விதிகள் ரத்து. ஆளுநர் வில்லியம் பென்டிங்கும் தளபதி க்ராடாக்கும் திரும்ப அழைக்கப்பட்டாங்க. தோத்த புரட்சி கூட கம்பெனியைப் பணிய வச்சது.", "{OFF}, handing over a cancelled order paper to a clerk, a turban on the table, grey office light.", "உத்தரவு ரத்து!", ""),
  ("வேலூர் தோத்துச்சு. ஆனா ஒரு விதை விழுந்துச்சு. அது முளைக்க 51 வருஷம் ஆச்சு. 1857-ல என்ன நடந்துச்சு? அடுத்த பகுதியில பார்க்கலாம்.", "A small glowing seed sprouting through cracked stone in front of the Vellore Fort at sunrise.", "அடுத்த பகுதி: 1857", "")]),
("calm, the close",
 [("தேர்வுக்கு நினைவு வச்சுக்கோங்க. வேலூர் கலகம், 10 ஜூலை 1806. காரணம், 1805 நவம்பர் உடை விதிகள். கில்லெஸ்பி கோட்டையை மீட்டார். கட்டபொம்மன், 17 அக்டோபர் 1799. பூலித்தேவன், 1755. சேனலை subscribe பண்ணுங்க.", "A glowing chalk-style notice with five short golden tags beside the Vellore Fort, a lit lamp, warm light.", "தேர்வு குறிப்பு", "")]),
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
thumb = [first("1857 புரட்சியைத்"), first("ஜூலை 10"), first("விடியும்போது")]
json.dump({"title": "தலைப்பாகைக்காக நடந்த புரட்சி! வேலூர் கலகம் 1806 – தேசிய இயக்கம் பகுதி 1", "shots": out, "scenes": scenes, "anims": {}, "thumb": thumb,
           "shorts": [[first("1805 நவம்பர்"), first("சிப்பாய்களுக்கு இது"), "தலைப்பாகை விதி வந்தது!", "வேலூர் கலகம் காரணம்"],
                      [first("ஜூலை 9"), first("விடியும்போது"), "திருமண இரவில் நடந்த புரட்சி!", "வேலூர் கலகம் 1806"],
                      [first("ஆனா அந்தக் கொடி"), first("ஆனா கம்பெனி கடைசியில"), "தோத்த புரட்சி கம்பெனியைப் பணிய வச்சது!", "வேலூர் கலகத்தின் விளைவு"]],
           "exam_cards": [
             "வேலூர் கலகம்: 10 ஜூலை 1806; வேலூர் கோட்டை; முதல் பெரிய சிப்பாய் கிளர்ச்சி (1857-க்கு 51 ஆண்டுகள் முன்பு).",
             "காரணம்: நவம்பர் 1805 புதிய உடை விதிகள் (மதச் சின்னம் தடை, தாடி மழிப்பு, வட்டத் தொப்பி); திப்பு சுல்தான் குடும்பம் கோட்டையில் சிறை.",
             "கலகம் அடக்கப்பட்டது: கேப்டன் கில்லெஸ்பி ஆற்காட்டிலிருந்து வந்து கோட்டையை மீட்டார்; உடை உத்தரவுகள் ரத்து; ஆளுநர் வில்லியம் பென்டிங் திரும்ப அழைக்கப்பட்டார்.",
             "பூலித்தேவன்: 1755 நெற்கட்டும்செவல்; ஹெரான், மஹ்ஃபூஸ் கான் படையை வென்றார்.",
             "கட்டபொம்மன்: 17.10.1799 கயத்தாறு தூக்கு; கர்னாடக ஒப்பந்தம் 31.7.1801: பாளையக்காரர் முறை ஒழிப்பு."]},
          open("tools/story/nm1.json", "w"), ensure_ascii=False, indent=1)
print(n, "shots", sum(len(s["nar"]) for s in out), "chars; thumb", thumb)
