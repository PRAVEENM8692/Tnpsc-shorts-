# Builds tools/story/nm6.json: Indian National Movement series, part 6 (final) - Quit India to Independence (approved 2026-12-16, "Script ok").
# Facts (general history): Cripps mission 3.1942; Quit India resolution 8.8.1942 Gowalia Tank, "Do or Die"; slogan by Yusuf Meherally; arrests 9.8.1942, Aga Khan Palace;
# Aruna Asaf Ali flag 9.8.1942; Matangini Hazra Tamluk 29.9.1942 aged 73; Congress Radio Usha Mehta from 27.8.1942, caught 11.1942; ~92,000 arrested (official);
# Mahadev Desai d. 15.8.1942; Kasturba d. 22.2.1944; Gandhi released 6.5.1944; INA trials Red Fort 1945; RIN mutiny 2.1946; Cabinet Mission 1946;
# Direct Action Day 16.8.1946; Attlee 20.2.1947; Mountbatten plan 3.6.1947; Radcliffe ~5 weeks; Independence 15.8.1947 (Japan surrender anniversary).
import json
C = {
 "GAN": "Mahatma Gandhi in 1942, a thin 72-year-old Indian man with round spectacles and a bald head, wearing a simple white dhoti and shawl, calm determined face",
 "NEH": "Jawaharlal Nehru in 1947, a handsome 57-year-old Indian man with a white cap and a white achkan with a red rose, a thoughtful and proud face",
 "ARU": "Aruna Asaf Ali, a 33-year-old Indian woman in a simple white sari with her hair tied back, determined face, holding a tricolour flag",
 "MAT": "Matangini Hazra, a frail 73-year-old Bengali woman in a plain white sari with grey hair, holding a tricolour flag, brave and calm",
 "USH": "Usha Mehta, a 22-year-old Indian woman in a simple sari with short hair, speaking quietly into a microphone in a dim secret room",
 "BOS": "Subhas Chandra Bose, a 46-year-old Indian man with round glasses in a military uniform and cap, strong determined face",
 "MOU": "Lord Mountbatten, the last British Viceroy of India, a tall handsome Englishman in a white naval uniform with medals",
 "RAD": "Cyril Radcliffe, a serious English lawyer in a dark suit and glasses, bent over a large map with a pen",
 "POL": "British-led Indian policemen in khaki uniforms with long steel-tipped bamboo lathis",
 "CRO": "a huge crowd of Indian men and women in white khadi with tricolour flags",
}
G = [
("tense and gripping, the hook",
 [("1942. உலகமே போர்ல எரிஞ்சுகிட்டிருந்தது. ஜப்பான் படை சிங்கப்பூரையும் ரங்கூனையும் பிடிச்சு, இந்திய எல்லை வரைக்கும் வந்துடுச்சு. இந்தியர்கள் கிட்ட கேட்காமலேயே, ஆங்கிலேயர் இந்தியாவை போருக்குள்ள இழுத்து விட்டிருந்தாங்க.", "A dark 1942 map of Asia with red arrows of an advancing army sweeping through Burma toward India, a burning city on the horizon, dramatic light.", "1942: நெருப்பில் உலகம்", "")]),
("serious, the Cripps offer",
 [("1942 மார்ச். கிரிப்ஸ் தூதுக்குழு வந்தது. சலுகை: போர் முடிஞ்ச பிறகு டொமினியன் அந்தஸ்து. காந்தி இதை 'வீழ்ந்துகிட்டிருக்கற வங்கி மேல போட்ட, தேதி தள்ளின காசோலை'ன்னு சொன்னதா சொல்வாங்க. காங்கிரஸ் நிராகரிச்சது.", "A British envoy in a dark suit holding out a paper to a group of Indian leaders in white across a long table in a Delhi room, the leaders shaking their heads, grey light.", "கிரிப்ஸ் தூதுக்குழு, 1942", ""),
  ("அப்போ காந்தி முடிவு பண்ணினார்: இனி பேச்சு இல்லை, ஆங்கிலேயர் இப்பவே வெளியேறணும். இந்த முழக்கத்தை 'வெள்ளையனே வெளியேறு'ன்னு சுருக்கமா மாத்தினவர், பம்பாய் மேயர் யூசுஃப் மெஹரலி.", "{GAN} sitting at a low desk in an ashram room at night, writing, a lamp beside him, a wall poster of two bold words in the background.", "வெள்ளையனே வெளியேறு!", "")]),
("powerful, Gowalia Tank",
 [("1942 ஆகஸ்ட் 8. பம்பாய், கோவாலியா டேங்க் மைதானம். தீர்மானம் நிறைவேறிச்சு. காந்தி ஒரு மணி நேரத்துக்கு மேல பேசினார்: 'இந்த நொடியிலிருந்து உங்களை நீங்களே சுதந்திர மனிதரா நினைங்க. செய் அல்லது செத்து மடி!'", "{GAN} speaking on a stage at night to {CRO} filling a vast open ground in Bombay, one hand raised, bright spotlights.", "செய் அல்லது செத்து மடி!", ""),
  ("ஆனா விடியறதுக்கு முன்னாடியே, ஆகஸ்ட் 9 அதிகாலை, காந்தி, நேரு, படேல் எல்லாரும் கைது. காந்தி புனே ஆகா கான் மாளிகையில சிறை. ஒரே இரவுல தலைவர்களே இல்லாம போச்சு இயக்கம்.", "{POL} leading {GAN} out of a dark building at dawn into a waiting car, the street empty, grey early light.", "9 ஆகஸ்ட் 1942, அதிகாலை", "")]),
("dramatic, the people rise",
 [("அப்போ மக்களே தலைவர் ஆனாங்க. அன்னைக்கே, அதே கோவாலியா மைதானத்துல, 33 வயசு அருணா ஆசஃப் அலி காங்கிரஸ் கொடியை ஏத்தினார்.", "{ARU} raising the tricolour flag on a pole on an open ground, a crowd cheering around her, police standing back, bright morning light.", "அருணா ஆசஃப் அலி", ""),
  ("தண்டவாளம், தந்திக் கம்பி, அரசு அலுவலகங்கள்... நாடு முழுக்க போராட்டம். அரசு கடுமையா ஒடுக்கிச்சு. அரசாங்கக் கணக்குப்படியே ஒரு வருஷத்துல 90,000-க்கு மேல கைது.", "{CRO} marching on a street while {POL} charge with lathis, smoke and dust rising, dramatic light.", "90,000+ கைது", ""),
  ("வங்காளம், தம்லுக்ல 73 வயசு மாதங்கினி ஹஸ்ரா கொடியோட முன்னாடி போனாங்க. குண்டடி பட்டு விழுந்தாங்க, கடைசி வரை 'வந்தே மாதரம்'ன்னு சொல்லிகிட்டே, கொடியை கீழ விடலை.", "{MAT} walking forward with the tricolour flag held high in front of a line of marchers, soldiers ahead of her, a golden dusty light.", "மாதங்கினி ஹஸ்ரா, 73", "")]),
("proud, the underground",
 [("உத்தரப் பிரதேசம் பாலியா, வங்காளம் தம்லுக், மகாராஷ்டிரா சதாரா – இங்கல்லாம் சில மாசம் மக்களே தனி அரசாங்கம் நடத்தினாங்க.", "Villagers in white sitting in a village council under a banyan tree with a tricolour flag, a local people's court in session, warm light.", "மக்கள் அரசாங்கம்", ""),
  ("1942 ஆகஸ்ட் 27. 22 வயசு உஷா மேத்தா, ரகசிய 'காங்கிரஸ் வானொலி'யை ஆரம்பிச்சார். இடத்தை மாத்தி மாத்தி மூணு மாசம் ஒலிபரப்பினாங்க. நவம்பர்ல பிடிபட்டு 4 வருஷ சிறை.", "{USH} broadcasting from a hidden room with a small radio transmitter, a candle and curtains drawn, tense secret mood.", "காங்கிரஸ் வானொலி", "")]),
("sad, the prison losses",
 [("சிறைக்குள்ளயும் இழப்பு. காந்தியோட செயலர் மகாதேவ் தேசாய் 1942-லயே மறைஞ்சார். 1944 பிப்ரவரி 22, கஸ்தூரிபா அதே ஆகா கான் மாளிகையில உயிர் விட்டார். 1944 மே காந்தி விடுதலை ஆனார்.", "{GAN} sitting quietly on the floor of a large old palace room that serves as a prison, holding an elderly woman's hand, soft sad light.", "ஆகா கான் மாளிகை", "")]),
("energetic, the army and the navy",
 [("இன்னொரு பக்கம், சுபாஷ் சந்திர போஸ் 'டெல்லி சலோ'ன்னு இந்திய தேசிய ராணுவத்தை நடத்தினார். போர் முடிஞ்சதும் செங்கோட்டையில ஐ.என்.ஏ வீரர்கள் விசாரணை, நாடு முழுக்க கொந்தளிப்பு. 1946 பிப்ரவரி பம்பாயில கடற்படை கலகம். 'இந்தியப் படைகளை இனி நம்ப முடியாது'ன்னு ஆங்கிலேயருக்குப் புரிஞ்சது.", "{BOS} addressing rows of uniformed Indian National Army soldiers in a jungle clearing, a flag behind them, dramatic light.", "டெல்லி சலோ!", "")]),
("grave, partition begins",
 [("1946. இங்கிலாந்துல அட்லி அரசு. கேபினட் மிஷன் வந்தது; ஒற்றுமை திட்டம் தோத்தது. 1946 ஆகஸ்ட் 16, முஸ்லிம் லீக் 'நேரடி நடவடிக்கை நாள்' – கல்கத்தாவில கொடூரக் கலவரம், ஆயிரக்கணக்கானோர் இறந்தாங்க.", "A smoky quiet Calcutta street at dusk with closed shops and a few tense figures in the distance, grey sad light.", "கேபினட் மிஷன், 1946", ""),
  ("1947 பிப்ரவரி: '1948 ஜூனுக்குள்ள வெளியேறுவோம்'ன்னு அட்லி அறிவிப்பு. புது வைஸ்ராய் மவுண்ட்பேட்டன், ஜூன் 3 திட்டம்: இந்தியா, பாகிஸ்தான்னு பிரிவினை. தேதியை முன்னாடி கொண்டு வந்து, 1947 ஆகஸ்ட் 15.", "{MOU} standing in front of a large map of India with a pointer, a calendar on the wall circled in red, serious mood.", "மவுண்ட்பேட்டன் திட்டம்", "")]),
("heavy, the line",
 [("எல்லை வரைஞ்சவர் சிரில் ராட்கிளிஃப். இதுக்கு முன்னாடி இந்தியாவையே பார்த்ததில்லை, சுமார் 5 வாரத்துல கோடு போட்டார். ஒரு கோடிக்கும் மேல மக்கள் வீடு வாசலை விட்டு இடம் பெயர்ந்தாங்க.", "{RAD} drawing a boundary line across a large map of India with a pen, a dim office, then long lines of refugees on a dusty road in the corner.", "5 வாரத்தில் ஒரு கோடு", "")]),
("emotional, midnight",
 [("1947 ஆகஸ்ட் 14 நள்ளிரவு, நேரு: 'பல வருஷங்களுக்கு முன்னாடி விதியோட ஒரு ஒப்பந்தம் போட்டோம்.' ஆனா போராட்டத்தோட நாயகன் காந்தி, அந்த நாள்ல டெல்லியில இல்லை. கல்கத்தாவில கலவரத்தை அடக்க விரதம் இருந்தார்.", "{NEH} speaking at a microphone at midnight in a great hall, a crowd standing and listening, a clock showing midnight, golden emotional light.", "நள்ளிரவு சுதந்திரம்", "")]),
("warm, the fact",
 [("சுவாரசியம்: ஆகஸ்ட் 15-ஐ தேர்ந்தெடுத்தவர் மவுண்ட்பேட்டன். 1945-ல ஜப்பான் சரணடைஞ்ச நாள்ங்கிறதால.", "A calendar page with August 15 circled in gold, a vintage fountain pen beside it, warm studio light.", "ஏன் ஆகஸ்ட் 15?", "")]),
("calm, the close",
 [("தேர்வுக்கு: கிரிப்ஸ் தூதுக்குழு மார்ச் 1942. வெள்ளையனே வெளியேறு தீர்மானம் 8 ஆகஸ்ட் 1942. ஐ.என்.ஏ விசாரணை 1945. கேபினட் மிஷன் 1946. மவுண்ட்பேட்டன் திட்டம் 3 ஜூன் 1947. சுதந்திரம் 15 ஆகஸ்ட் 1947. சேனலை சப்ஸ்கிரைப் பண்ணுங்க.", "A glowing chalk-style notice with six short golden tags beside the tricolour flag and a lit lamp, warm light.", "தேர்வு குறிப்பு", "")]),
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
thumb = [first("1942 ஆகஸ்ட் 8"), first("அப்போ மக்களே"), first("1947 ஆகஸ்ட் 14")]
# Shorts (hook cut from the Long video; 60 s max): [first shot, last shot, short title, sub]
s_gow, s_aru, s_mid = first("1942 ஆகஸ்ட் 8"), first("அப்போ மக்களே"), first("1947 ஆகஸ்ட் 14")
json.dump({"title": "வெள்ளையனே வெளியேறு → நள்ளிரவு சுதந்திரம்! – தேசிய இயக்கம் பகுதி 6", "shots": out, "scenes": scenes, "anims": {}, "thumb": thumb,
           "shorts": [[s_gow, s_gow + 1, "செய் அல்லது செத்து மடி!", "காந்தி 1942"], [s_aru, s_aru + 2, "73 வயது, கொடியோடு!", "மாதங்கினி ஹஸ்ரா"], [first("எல்லை வரைஞ்சவர்"), s_mid, "5 வாரத்தில் ஒரு கோடு", "பிரிவினை 1947"]],
           "exam_cards": ["கிரிப்ஸ் தூதுக்குழு: மார்ச் 1942; வெள்ளையனே வெளியேறு தீர்மானம்: 8.8.1942 (கோவாலியா டேங்க், பம்பாய்).",
                          "கைது: 9.8.1942; அருணா ஆசஃப் அலி கொடி; உஷா மேத்தா காங்கிரஸ் வானொலி (27.8.1942); மாதங்கினி ஹஸ்ரா (தம்லுக்).",
                          "ஐ.என்.ஏ விசாரணை: 1945; கடற்படை கலகம்: பிப்ரவரி 1946; கேபினட் மிஷன்: 1946; நேரடி நடவடிக்கை நாள்: 16.8.1946.",
                          "அட்லி அறிவிப்பு: 20.2.1947; மவுண்ட்பேட்டன் திட்டம்: 3.6.1947; ராட்கிளிஃப் கோடு.",
                          "சுதந்திரம்: 15.8.1947."]},
          open("tools/story/nm6.json", "w"), ensure_ascii=False, indent=1)
print(n, "shots", sum(len(s["nar"]) for s in out), "chars; thumb", thumb)
d = json.load(open("tools/story/nm6.json"))
for s in d["shorts"]:
    c = sum(len(x["nar"]) for x in d["shots"] if s[0] <= x["n"] <= s[1]); print(s[0], s[1], c, round(c * 0.1116), "s")
