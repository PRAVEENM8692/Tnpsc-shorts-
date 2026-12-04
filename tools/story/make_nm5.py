# Builds tools/story/nm5.json: Indian National Movement series, part 5 - Salt March and Vedaranyam (approved 2026-12-04, "Script ok").
# Facts checked 2026-12-02: Wikiwand Salt March (salt monopoly 1882, salt tax 8.2% of revenue, letter to Irwin 2.3.1930 with 11 demands, "bread vs stone",
# march from 12.3.1930 with 78 volunteers, ~387 km, 24 days, 48 villages, Dandi 5.4.1930, salt law broken 6.4.1930 8:30 am, 60,000+ arrested,
# Sarojini Naidu, Dharasana, Webb Miller reached 1,350 newspapers, Time Man of the Year 1930, inspired Martin Luther King, Gandhi-Irwin Pact 1931);
# Wikiwand Vedaranyam March (Rajaji, from Tiruchirappalli 13.4.1930, ~150 volunteers, ~240 km, salt made 28.4.1930, Rajaji jailed 6 months).
# Final slogan "செய் அல்லது செத்து மடி" (1942): general history.
import json
C = {
 "GAN": "Mahatma Gandhi in 1930, a thin 61-year-old Indian man with round spectacles and a shaved head, wearing a simple white dhoti and shawl, holding a long walking stick, calm determined face",
 "IRW": "Lord Irwin, the British Viceroy of India, a tall formal Englishman in a dark morning coat at a large desk in a grand office, cold expression",
 "RAJ": "C. Rajagopalachari (Rajaji), a thin Tamil man of 50 with round spectacles, a receding hairline, a white khadi dhoti and shawl, a kind but firm face",
 "SAR": "Sarojini Naidu, a middle-aged Indian woman in a simple sari with her hair tied back, standing with great dignity",
 "POL": "British-led Indian policemen in khaki uniforms with long steel-tipped bamboo lathis raised",
 "SEA": "a wide sunlit sea shore with white salt crystals drying on flat sand and gentle waves",
}
G = [
("curious and gripping, the hook",
 [("1930. காந்தி ஒரு கேள்வியோட யோசிச்சார்: ஒட்டுமொத்த இந்தியாவையும் ஒரே நேரத்தில் எழுப்ப, ஒவ்வொருத்தருக்கும் புரியற ஒரு விஷயம் எது? பதில்: உப்பு.", "{GAN}, sitting alone at a charkha in the Sabarmati Ashram at dawn, a small bowl of white salt in front of him, thoughtful.", "ஒரு சிட்டிகை உப்பு!", "")]),
("steady and serious, the unfair law",
 [("1882 உப்புச் சட்டப்படி, உப்பு தயாரிப்பு முழுக்க ஆங்கிலேய அரசுக்கே சொந்தம். கடல் தண்ணீரை காய்ச்சினா இலவசமா கிடைக்கற உப்பை, இந்தியர்கள் வரி கட்டி வாங்கணும். ஏழைங்க மேல விழுந்த பெரிய சுமை இது. இந்த வரி, அரசின் மொத்த வருமானத்தில 8.2 சதவீதம்!", "A poor Indian family counting a few coins to buy a tiny packet of salt at a government shop, a British official behind the counter, while the sea shines in the distance.", "உப்பு வரி: 8.2%", "")]),
("tense, the letter",
 [("1930 மார்ச் 2. காந்தி வைஸ்ராய் இர்வினுக்கு கடிதம் எழுதினார்: நில வரியைக் குறை, ராணுவச் செலவைக் குறை, வெளிநாட்டுத் துணிக்கு வரி போடு, உப்பு வரியை ஒழி. இப்படி 11 கோரிக்கைகள்.", "{GAN} writing a long letter by lamplight at a low desk, a pen in his hand, a pile of pages beside him.", "11 கோரிக்கைகள்", ""),
  ("இர்வின் அந்தக் கடிதத்தைப் பொருட்படுத்தவே இல்ல. காந்தி சொன்னார்: நான் ரொட்டி கேட்டேன், கல் கிடைச்சது.", "{IRW}, tossing aside an unopened letter on his desk without a glance, a tall window behind him.", "ரொட்டி கேட்டேன், கல் கிடைச்சது", "")]),
("energetic and inspiring, the march",
 [("1930 மார்ச் 12. சபர்மதி ஆசிரமத்திலிருந்து 78 தொண்டர்களோட காந்தி கிளம்பினார். போக வேண்டிய தூரம் சுமார் 387 கிலோமீட்டர், 24 நாட்கள், 48 கிராமங்கள் வழியா, கடற்கரைக் கிராமம் தண்டி வரை.", "{GAN} leading a line of 78 white-clad volunteers walking on a dusty Gujarat village road at sunrise, walking stick in hand, a long shadow ahead.", "78 தொண்டர்கள், 387 கி.மீ.", ""),
  ("போகப் போக, ஊர் ஊரா மக்கள் கூடினாங்க. வழிநெடுக தண்ணீர் தெளிச்சு, பூ தூவி வரவேற்றாங்க.", "Villagers on both sides of a dusty road sprinkling water and flowers as {GAN} and his volunteers pass by, golden morning light.", "ஊர் ஊராக மக்கள்", "")]),
("triumphant, Dandi",
 [("ஏப்ரல் 5, தண்டி கடற்கரையை அடைஞ்சாங்க. ஏப்ரல் 6 காலை 8:30 மணி. காந்தி குனிஞ்சு, கடற்கரை சேற்றிலிருந்த உப்பை கையில எடுத்தார். சட்டம் உடைஞ்சது!", "{GAN} bending down on the Dandi beach and lifting a handful of salt-crusted mud and salt in his palm, volunteers and waves behind him, bright morning light.", "தண்டி, 6 ஏப்ரல் 1930", ""),
  ("அந்த ஒரு சிட்டிகை உப்பு, நாடு முழுக்க நெருப்பா பரவியது.", "People all along an Indian coastline boiling sea water in pots and collecting salt on the shore, smoke rising, joyful crowds.", "நாடு முழுக்க நெருப்பு", "")]),
("proud and warm, Vedaranyam",
 [("இப்போ தமிழ்நாடு. ராஜாஜி, தண்டியைப் போலவே தமிழ்நாட்டிலும் செய்யணும்னு முடிவு பண்ணார். 1930 ஏப்ரல் 13. திருச்சியிலிருந்து சுமார் 150 தொண்டர்களோட கிளம்பினார். இலக்கு: தஞ்சை மாவட்டக் கடற்கரை நகரம் வேதாரண்யம். தூரம் சுமார் 240 கிலோமீட்டர்.", "{RAJ} leading about 150 volunteers in white khadi out of Tiruchirappalli on a Tamil road with coconut palms and green paddy fields, morning light.", "வேதாரண்யம் யாத்திரை", ""),
  ("நடக்க நடக்க கிராம மக்கள் வழிநெடுக வரவேற்பு கொடுத்தாங்க. ஏப்ரல் 28 அன்று வேதாரண்யம் கடற்கரையில, தொண்டர்கள் கடல் நீரிலிருந்து உப்பை எடுத்து சட்டத்தை உடைச்சாங்க.", "{RAJ} and Tamil volunteers at the Vedaranyam shore lifting salt from drying pans, the blue sea behind them, bright sunlight.", "வேதாரண்யம், 28 ஏப்ரல்", ""),
  ("போலீஸ் வந்து கைது செஞ்சது. ராஜாஜிக்கு 6 மாத சிறை.", "{POL} arresting {RAJ} gently on the Vedaranyam beach as volunteers watch silently, tense afternoon light.", "ராஜாஜிக்கு 6 மாத சிறை", "")]),
("dramatic, the country rises",
 [("நாடு முழுக்க இதே நிலை. 60,000-க்கு மேல பேர் கைது. முதல் முறையா லட்சக்கணக்கான பெண்கள் வீட்டை விட்டு வெளியே வந்து போராடினாங்க.", "Hundreds of Indian women in saris marching together in a street with the tricolour flag, police vans waiting at the end of the road.", "60,000+ கைது", ""),
  ("1930 மே 4-5 நள்ளிரவு, காந்தி கைது. அடுத்து தரசனா உப்பளத்தில் சத்தியாகிரகத்தை சரோஜினி நாயுடு வழிநடத்தினார். போலீஸ் தடியடி நடத்தி, அமைதியா நின்னவங்களை அடிச்சாங்க.", "{POL} charging at rows of calm unarmed volunteers kneeling in front of a salt works fence, {SAR} standing at the front, dust and dramatic light.", "தரசனா", ""),
  ("செய்தியாளர் வெப் மில்லர் எழுதிய அறிக்கை, சுமார் 1,350 பத்திரிகைகளில வெளியாகி, உலகமே அதிர்ந்தது.", "A foreign newspaper reporter writing urgently in a notebook beside the salt works fence, volunteers falling in the background, grey tense light.", "1,350 பத்திரிகைகள்", "")]),
("reflective and proud, the legacy",
 [("சுவாரசியம்: டைம் பத்திரிகை, 1930-ன் ஆண்டின் மனிதர்னு காந்தியை அறிவிச்சது. இந்த உப்பு நடைப்பயணம், பின்னாடி அமெரிக்காவில மார்ட்டின் லூதர் கிங்கையும் ஊக்குவிச்சது.", "A 1930s magazine cover style illustration of an elderly man with round spectacles walking with a stick, a red border and a gold frame, soft studio light.", "டைம்: ஆண்டின் மனிதர்", ""),
  ("1931. காந்தி விடுதலை ஆனார். வைஸ்ராய் இர்வினோட சமமா உட்கார்ந்து பேசினார். முடிவு: காந்தி-இர்வின் ஒப்பந்தம். ஒரு ஆங்கிலேய வைஸ்ராய், ஒரு இந்தியத் தலைவரோட சமமா பேசினது இதுவே முதல் முறை.", "{GAN} and {IRW} sitting across a table as equals in a grand Delhi room, papers between them, warm light.", "காந்தி-இர்வின் ஒப்பந்தம்", "")]),
("hopeful, the bridge",
 [("அடுத்த கட்டத்தில வட்டமேசை மாநாடு, இரண்டாம் உலகப் போர் எல்லாம் வரப் போகுது. 1942-ல காந்தி ஒரு புது முழக்கத்தை அறிவிக்கப் போறார்: செய் அல்லது செத்து மடி! அடுத்த, இறுதிப் பகுதியில.", "{GAN} standing on a stage at night before an enormous crowd, one raised hand, the dark sky and a few stars above.", "அடுத்த இறுதிப் பகுதி", "")]),
("calm, the close",
 [("தேர்வுக்கு நினைவு வச்சுக்கோங்க. தண்டி யாத்திரை, 12 மார்ச் 1930, 78 தொண்டர்கள். சட்ட மீறல், 6 ஏப்ரல் 1930. வேதாரண்யம், ராஜாஜி, 13 ஏப்ரல் 1930. காந்தி-இர்வின் ஒப்பந்தம், 1931. சேனலை சப்ஸ்கிரைப் பண்ணுங்க.", "A glowing chalk-style notice with five short golden tags beside a pinch of salt and a lit lamp, warm light.", "தேர்வு குறிப்பு", "")]),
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
thumb = [first("ஏப்ரல் 5"), first("1930 மார்ச் 12"), first("இப்போ தமிழ்நாடு")]
json.dump({"title": "ஒரு சிட்டிகை உப்பு, ஒரு பேரரசு! – தேசிய இயக்கம் பகுதி 5", "shots": out, "scenes": scenes, "anims": {}, "thumb": thumb,
           "shorts": [[first("1930 மார்ச் 2"), first("இர்வின்"), "ரொட்டி கேட்டேன், கல் கிடைச்சது!", "காந்தியின் கடிதம்"],
                      [first("1930 மார்ச் 12"), first("அந்த ஒரு சிட்டிகை"), "தண்டி உப்பு யாத்திரை", "78 தொண்டர்கள்"],
                      [first("இப்போ தமிழ்நாடு"), first("போலீஸ் வந்து"), "தமிழ்நாட்டின் உப்பு யாத்திரை", "வேதாரண்யம் 1930"]],
           "exam_cards": [
             "உப்புச் சட்டம்: 1882; உப்பு வரி அரசு வருமானத்தில் 8.2%.",
             "இர்வினுக்குக் கடிதம்: 2.3.1930; 11 கோரிக்கைகள்.",
             "தண்டி யாத்திரை: 12.3.1930; 78 தொண்டர்கள்; சுமார் 387 கி.மீ.; 24 நாட்கள்; சட்ட மீறல் 6.4.1930.",
             "வேதாரண்யம் யாத்திரை: ராஜாஜி; 13.4.1930 திருச்சி முதல்; உப்பு எடுத்தது 28.4.1930; 6 மாத சிறை.",
             "தரசனா: சரோஜினி நாயுடு; வெப் மில்லர் அறிக்கை. காந்தி-இர்வின் ஒப்பந்தம்: 1931."]},
          open("tools/story/nm5.json", "w"), ensure_ascii=False, indent=1)
print(n, "shots", sum(len(s["nar"]) for s in out), "chars; thumb", thumb)
d = json.load(open("tools/story/nm5.json"))
for s in d["shorts"]:
    c = sum(len(x["nar"]) for x in d["shots"] if s[0] <= x["n"] <= s[1]); print(s[0], s[1], c, round(c * 0.1116), "s")
