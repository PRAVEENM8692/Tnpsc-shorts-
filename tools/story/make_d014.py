# Builds tools/story/d014.json: daily Long video 14 - TN Administration: Panchayat Raj in Tamil Nadu (73rd Amendment 24 Apr 1993, TN Panchayats Act 1994, gram sabha 6 times a year; web-checked 25-12-2026).
# Facts checked: Ganga Water Treaty signed 12 Dec 1996 (Deve Gowda / Sheikh Hasina), 30 years, expired 12 Dec 2026 without renewal; web-checked 25-12-2026.
import json
S = [
("ஒரு ஆறு ரெண்டு நாடுகளுக்கு நடுவுல ஓடுது. அந்த தண்ணீரை யாரு எவ்வளவு எடுக்கணும்னு முப்பது வருஷமா ஒரு ஒப்பந்தம் சொல்லிட்டிருந்தது. 2026 டிசம்பர் 12ம் தேதி அந்த ஒப்பந்தம் முடிஞ்சுடுச்சு. புதுசா எதுவும் கையெழுத்தாகல. இந்தியா, வங்கதேசம் நடுவுல இருக்கற கங்கை நீர்ப் பகிர்வு ஒப்பந்தத்தோட கதையை இன்னைக்கு பார்க்கலாம்.",
 "A wide river at dusk flowing between two shores with a large barrage and its gates in the distance, realistic, no readable text.", "ஒப்பந்தம் முடிந்தது"),
("கங்கை இமயமலையில கங்கோத்ரி பனிப்பாறையில இருந்து புறப்பட்டு இந்தியா வழியா பாயுது. மேற்கு வங்காளத்துல வந்து, வங்கதேசத்துக்குள்ள நுழையுது. அங்க அதுக்கு பத்மா ஆறுன்னு பேரு. இந்தியாவும் வங்கதேசமும் பகிர்ந்துக்குற ஆறுகள் மொத்தம் 54ன்னு சொல்றாங்க. அதுல கங்கை ரொம்ப முக்கியம்.",
 "A river map from the Himalayas flowing across India and Bangladesh in a stylised illustration, soft colours, no readable text.", "கங்கை, பத்மா"),
("இந்த சிக்கலுக்கு மையம் ஃபராக்கா தடுப்பணை. மேற்கு வங்காளத்தோட முர்ஷிதாபாத் மாவட்டத்துல இருக்கு. 1975ல செயல்படத் தொடங்கினது. இதோட நோக்கம், கொல்கத்தா துறைமுகத்துக்குப் போற ஹூக்ளி ஆற்றுல வண்டல் படியாம இருக்க கங்கை நீரைத் திருப்பிவிடுறது. அந்தத் திருப்பம் வங்கதேசத்துக்குப் போற தண்ணீரைக் குறைக்கும்னு அங்க கவலை.",
 "A huge barrage with open gates over a broad river in West Bengal and a feeder canal beside it, realistic, no readable text.", "ஃபராக்கா தடுப்பணை"),
("அதனால இந்தப் பிரச்சினை புதுசு இல்ல. 1977ல இந்தியாவும் வங்கதேசமும் ஒரு ஐந்து வருஷ ஒப்பந்தம் போட்டாங்க. அதுக்குப் பிறகு சில குறுகிய கால ஒப்பந்தங்களும் புரிந்துணர்வுகளும் வந்து போச்சு. ஒரு காலத்துல ஒப்பந்தமே இல்லாத இடைவெளியும் இருந்துச்சு. நிரந்தரத் தீர்வு தேவைன்னு ரெண்டு நாடுகளும் உணர்ந்தாங்க. அதுக்கான பேச்சுவார்த்தை பல வருஷம் நடந்தது.",
 "Two officials at a negotiation table with a river map between them, formal mood, realistic, faces soft, no readable text.", "1977 ஒப்பந்தம்"),
("1996 டிசம்பர் 12ம் தேதி டெல்லியில கையெழுத்தான ஒப்பந்தம்தான் இந்த முப்பது வருஷ ஒப்பந்தம். இந்தியப் பிரதமர் எச். டி. தேவ கவுடா. வங்கதேசப் பிரதமர் ஷேக் ஹசீனா. இதோட காலம் முப்பது வருஷம். அதாவது 2026 டிசம்பர் 12ல முடியும்னு ஆரம்பத்துலேயே தெரிஞ்சது.",
 "A signing ceremony with two leaders and the flags of India and Bangladesh on the table, formal mood, realistic, faces soft, no readable text.", "12 டிசம்பர் 1996"),
("இந்த ஒப்பந்தம் என்ன சொல்லுச்சு? ஆண்டு முழுக்க இல்ல, வறட்சிக் காலத்துக்கு மட்டும். ஜனவரி 1ல இருந்து மே 31 வரை, ஒவ்வொரு பத்து நாள் காலத்துக்கும் ஃபராக்காவுல இருந்து யாருக்கு எவ்வளவு தண்ணீர்னு ஒரு சூத்திரம் வச்சாங்க. அந்த நேரத்துலதான் தண்ணீருக்கு அதிக தட்டுப்பாடு. மழைக்காலத்துல ஆத்துல தண்ணீர் தாராளமா இருக்கும், அதனால அப்போ பகிர்வு பிரச்சினையா மாறுறதில்ல. வறட்சிக் காலத்துல ஒவ்வொரு கன அடி தண்ணீரும் முக்கியம். அதனாலதான் அந்தக் காலத்துக்கு மட்டும் ஒப்பந்தம் கணக்குப் போட்டது.",
 "A dry riverbed in summer with cracked soil and a small stream flowing in the middle, realistic, no readable text.", "வறண்ட காலம்"),
("இந்த ஒப்பந்தம் முடிஞ்சதும் என்ன நடந்தது? வங்கதேசம் புதுப்பிக்க பேச்சுவார்த்தை நடத்தணும்னு இந்தியாவுக்கு நாலு தடவை கடிதம் எழுதியதா செய்திகள் சொல்லுது. ஆனா 2026 டிசம்பர் 12ம் தேதி வரை புதுப்பிப்பு எதுவும் முடிவாகல. வங்கதேசம் குறைந்தபட்சத் தண்ணீருக்கு உத்தரவாதம் கேக்குது. இந்தியா தன்னோட தேவைகளையும் பார்க்கணும்னு சொல்லுது.",
 "Two stacks of letters on a desk and a calendar showing a circled date, serious mood, realistic, no readable text.", "புதுப்பிப்பு இல்லை"),
("இப்போ சட்டப்படி என்ன நிலை? ஒப்பந்தம் முடிஞ்சதால பகிர்வு சூத்திரம் இனி கட்டுப்படுத்தாது. இருந்தாலும் இந்தியா திடீர்னு தண்ணீரை நிறுத்திடும்னு அர்த்தம் இல்ல. அடுத்த வறட்சிக் காலம் 2027 ஜனவரி 1ல தொடங்குது. அதுக்குள்ள ஏதாவது இடைக்கால ஏற்பாடு வருமான்னு எல்லாரும் பார்க்கிறாங்க. இதுவரை எந்த அறிவிப்பும் இல்ல. அதனால இந்த நிலைமை எப்படி மாறுதுன்னு தேர்வுக்குத் தயாராகுறவங்க தொடர்ந்து கவனிக்கணும்.",
 "A calendar page turning to the first of January beside a river barrage at dawn, realistic, no readable text.", "ஜனவரி 1, 2027"),
("ரெண்டு நாடுகளுக்கும் தண்ணீர் பேச்சுவார்த்தைக்கு ஒரு நிரந்தர அமைப்பு இருக்கு. அது இந்திய வங்கதேச கூட்டு நதி ஆணையம். 1972ல அமைக்கப்பட்டது. இதுல ரெண்டு நாட்டு தொழில்நுட்ப வல்லுநர்களும் சந்தித்து ஃபராக்காவுல தண்ணீர் அளவுகளைப் பார்ப்பாங்க. இந்த ஆண்டும் வங்கதேசக் குழு ஃபராக்காவுக்கு வந்து பார்த்துட்டுப் போனதா செய்திகள் இருக்கு.",
 "Experts of two delegations walking along a river barrage and measuring water flow, realistic, faces soft, no readable text.", "கூட்டு நதி ஆணையம், 1972"),
("ஃபராக்கா தடுப்பணையில இருந்து கிளம்புற தண்ணீர் ஒரு பெரிய கால்வாய் வழியா ஹூக்ளிக்குப் போகுது. அந்தக் கால்வாய் சுமார் 38 கிலோமீட்டர் நீளம். அதுல ஒரு குறிப்பிட்ட அளவு தண்ணீர் கொல்கத்தா பக்கம் போகும். மீதி தண்ணீர் பத்மாவா வங்கதேசத்துக்குப் போகும். இதனாலதான் எவ்வளவு இந்தப் பக்கம், எவ்வளவு அந்தப் பக்கம்னு தெளிவா எண்ணிப் பகிர வேண்டியிருக்கு.",
 "A long feeder canal splitting from a barrage and a main river continuing beside it, aerial view, realistic, no readable text.", "ஹூக்ளி கால்வாய்"),
("வங்கதேசத்துக்கு இது ஏன் இவ்வளவு முக்கியம்? கங்கையோட வடிநிலத்தோட தண்ணீர் அந்த நாட்டோட வேளாண்மை, மீன்பிடி, குடிநீர், டெல்டாவுல கடல் நீர் உள்ள புகுறதைத் தடுக்கறதுக்குன்னு எல்லாத்துக்கும் தேவை. வறட்சிக் காலத்துல குறைஞ்ச தண்ணீர் வந்தா விவசாயம் பாதிக்கும். அதனாலதான் உத்தரவாதம் வேணும்னு கேக்குறாங்க. லட்சக்கணக்கான குடும்பங்களோட வாழ்க்கை இந்தத் தண்ணீரை நம்பியிருக்கு. அதனால இது வெறும் அரசியல் இல்ல, மக்களோட அன்றாட வாழ்க்கைப் பிரச்சினை.",
 "Farmers in a flat delta field irrigating paddy with a small canal at sunrise, realistic, faces soft, no readable text.", "வங்கதேசத்தின் கவலை"),
("இந்தியாவுக்கு என்ன முக்கியம்? கொல்கத்தா துறைமுகத்துக்குத் தண்ணீர், பீகார் உத்தரப் பிரதேசம் மேற்கு வங்காளத்துல குடிநீர், பாசனம், தொழிற்சாலைகள். அதோட வங்கதேசத்தோட தீஸ்தா ஆற்றுப் பகிர்வு இன்னும் முடிவாகாத இன்னொரு பிரச்சினை. ஆறுகள் நம்ம நாடுகளுக்கு நடுவுல உறவையும் தீர்மானிக்குது. அதனால பேச்சுவார்த்தை தொடரணும்னு நிபுணர்கள் சொல்றாங்க. ஆனா இதுல ஒவ்வொருத்தருக்கும் வேற வேற பார்வை இருக்கு, அதை நாம கவனிக்கணும்.",
 "A map pin on Kolkata port with a ship and a river leading into the Bay of Bengal, realistic, no readable text.", "இந்தியாவின் தேவை"),
("தேர்வுக்கு நினைவுல வச்சுக்கோங்க. கங்கை நீர்ப் பகிர்வு ஒப்பந்தம், 12 டிசம்பர் 1996, தேவ கவுடா, ஷேக் ஹசீனா, முப்பது வருஷம். காலாவதி 12 டிசம்பர் 2026. ஃபராக்கா தடுப்பணை, முர்ஷிதாபாத், மேற்கு வங்காளம். வறட்சிக் காலம் ஜனவரி முதல் மே வரை. வங்கதேசத்துல கங்கையோட பேரு பத்மா. வீடியோ பிடிச்சிருந்தா லைக் பண்ணுங்க, சேனலை சப்ஸ்கிரைப் பண்ணுங்க.",
 "A chalkboard with a river sketch two flags and a date circled, soft warm light, calm, no readable text.", "தேர்வுக்கு நினைவில்"),
]
tot=sum(len(s[0]) for s in S)
out=[{"n":i,"nar":nar,"scene":scene,"text":text} for i,(nar,scene,text) in enumerate(S,1)]
scenes=[(1,"curious, the hook"),(2,"clear, indirect tax"),(3,"serious, the old mess"),(4,"clear, the amendment"),(5,"proud, the launch"),(6,"clear, four types"),(7,"serious, the Council"),(8,"clear, what is outside"),(9,"steady, old slabs"),(10,"energetic, GST 2.0"),(11,"steady, the debate"),(12,"warm, for ordinary people"),(13,"calm, exam points")]
META = {
 "title": "Ganga Water Treaty Tamil 💧 கங்கை நீர் ஒப்பந்தம் முடிந்தது! இந்தியா–வங்கதேசம் | TNPSC Current Affairs",
 "thumb_big": "30 வருட ஒப்பந்தம் முடிந்தது!", "thumb_sub": "கங்கை நீர்ப் பிரச்சினை | TNPSC",
 "playlist": "TNPSC நடப்பு நிகழ்வுகள் | Long Videos",
 "tags": ["Ganga Water Treaty", "Ganga Water Treaty Tamil", "India Bangladesh water treaty", "Farakka Barrage", "கங்கை நீர் ஒப்பந்தம்", "ஃபராக்கா தடுப்பணை", "TNPSC current affairs", "TNPSC current affairs December 2026", "TNPSC international relations", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Tamil", "TNPSC Bites"],
 "desc": """கங்கை நீர்ப் பகிர்வு ஒப்பந்தம் (12 டிசம்பர் 1996) 2026 டிசம்பர் 12ல் புதுப்பிப்பு இல்லாமல் முடிந்தது. ஃபராக்கா தடுப்பணை, வறட்சிக் காலப் பகிர்வு, இந்தியா வங்கதேச உறவு. TNPSC நடப்பு நிகழ்வுகள் (டிசம்பர் 2026) எளிய தமிழில்.

இந்த வீடியோவில்:
• கங்கை, பத்மா ஆறு
• ஃபராக்கா தடுப்பணை
• 1977 ஒப்பந்தம் மற்றும் 1996 ஒப்பந்தம்
• ஜனவரி–மே வறட்சிக் காலப் பகிர்வு
• ஒப்பந்தம் முடிந்த பிறகு என்ன நிலை

TNPSC Group 1, 2, 4 தேர்வுக்கு பயனுள்ளது. தினமும் மாலை 6 மணிக்கு ஒரு புதிய TNPSC வீடியோ. SUBSCRIBE செய்யுங்கள்.

இந்த வீடியோவின் படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை.

#TNPSC #GangaWaterTreaty #CurrentAffairs #TNPSCBites"""}
json.dump({"title": META["title"], "meta": META, "shots": out, "scenes": scenes, "anims": {}, "thumb": [1, 3, 6], "shorts": [],
           "thumb_gen": {"titles": [], "picks": [], "sources": [], "queries": ["Farakka Barrage", "Ganges", "Padma River"],
                         "prompt": "Create a YouTube thumbnail, 16:9, high click-through, cinematic. Real photo of the Farakka Barrage with a dry riverbed, India and Bangladesh flags split in the sky, bold outlined yellow Tamil headline exactly: 30 வருட ஒப்பந்தம் முடிந்தது! Modern bold Tamil font, thick dark outline."},
           "exam_cards": ["கங்கை நீர் ஒப்பந்தம்: 12 டிசம்பர் 1996; தேவ கவுடா மற்றும் ஷேக் ஹசீனா.", "காலம் 30 வருடம்; காலாவதி 12 டிசம்பர் 2026.", "ஃபராக்கா தடுப்பணை: முர்ஷிதாபாத், மேற்கு வங்காளம்; 1975.", "பகிர்வு: வறட்சிக் காலம் ஜனவரி 1 முதல் மே 31 வரை.", "வங்கதேசத்தில் கங்கையின் பெயர் பத்மா."]},
          open("tools/story/d014.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(S), "shots", tot, "chars")
