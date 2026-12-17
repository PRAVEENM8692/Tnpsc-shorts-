# Builds tools/story/d002.json: daily Long video 2 - Geography (syllabus unit 3 + Tamil Nadu): the Cauvery river, its delta and the water dispute.
# Facts used: source Talakaveri, Brahmagiri hills, Kodagu; ~800 km; Dakshina Ganga; Hogenakkal; Mettur dam opened 1934 (~93 TMC; 1 TMC = 1000 million cubic feet; opening traditionally 12 June);
# river splits near Srirangam into Cauvery and Kollidam; Kallanai (Grand Anicut) traditionally credited to Karikala Chola, improved by Arthur Cotton in the 19th century; delta = Thanjavur/Tiruvarur/Nagapattinam; Poompuhar (Kaveripoompattinam);
# 1892 and 1924 agreements (Madras Presidency - Mysore), 1924 one valid 50 years; tribunal 1990; final award Feb 2007: TN 419, Karnataka 270, Kerala 30, Puducherry 7 TMC; Supreme Court 16 Feb 2018: Karnataka 284.75, TN 404.25; Cauvery Water Management Authority 2018;
# Vaigai, Tamirabarani (perennial), Palar, Thenpennai, Vellar.
import json
G = [
("curious and gripping, the hook",
 [("ஒரு ஆறு. நாலு பகுதிகள். நூறு வருஷத்துக்கு மேல நீளுற சண்டை. ஆனா அதே ஆறுதான் தமிழ்நாட்டோட நெற்களஞ்சியத்தையே உருவாக்கியிருக்கு. கர்நாடகா, கேரளா, தமிழ்நாடு, புதுச்சேரி, இந்த நாலு பகுதிகளும் உரிமை கொண்டாடுற ஆறு, காவிரி. இன்னைக்கு இதோட முழு கதையையும், தேர்வுக்குத் தேவையான எல்லா விவரத்தோடயும் பார்க்கலாம்.",
   "A wide golden-hour view of a mighty river flowing through green paddy fields of the Tamil Nadu delta, a stone dam far behind, dramatic sky, cinematic.", "ஒரு ஆறு, நாலு உரிமையாளர்கள்", ""),
  ("முதல்ல ஒரு கேள்வி. ஒவ்வொரு வருஷமும் வழக்கமா ஜூன் 12ம் தேதி மேட்டூர் அணையைத் திறக்கிறாங்க. டெல்டா விவசாயிகள் குறுவை சாகுபடிக்குத் தயாராகுறாங்க. ஆனா சில வருஷம் அணை நிறைஞ்சிருக்கும், சில வருஷம் காலியா இருக்கும். ஏன்? இதுக்கான பதில் காவிரியோட பயணத்துலயே இருக்கு.",
   "Mettur dam sluice gates opening with a rush of water, farmers waiting on the canal bank with spades, bright morning light, cinematic documentary style.", "ஜூன் 12: மேட்டூர் திறப்பு", "")]),
("clear and explaining, the source and the course",
 [("காவிரி பிறக்கிற இடம், கர்நாடகாவுல குடகு மாவட்டத்துல இருக்கற பிரம்மகிரி மலை. அந்த இடத்தோட பேர் தலைக்காவிரி. அதாவது மேற்குத் தொடர்ச்சி மலையிலதான் இது பிறக்குது. போன வீடியோவுல பார்த்தோமே, தென்மேற்குப் பருவமழை கொட்டுற அதே மலைதான்.",
   "Misty green Brahmagiri hills of Kodagu with a small sacred spring pool and a stone temple tank, soft morning fog, cinematic.", "தலைக்காவிரி, குடகு", ""),
  ("அங்க பிறந்து, சுமார் 800 கிலோமீட்டர் பயணம் பண்ணி, வங்காள விரிகுடாவுல கலக்குது. வழியில கர்நாடகாவுல ஹேமாவதி, ஹாரங்கி, கபினி மாதிரி துணை ஆறுகள் வந்து சேருது. தமிழ்நாட்டுல பவானி, நொய்யல், அமராவதி சேருது. தென்னிந்தியாவோட கங்கைன்னு, தட்சிணக் கங்கைன்னு இதை அழைக்கிறாங்க.",
   "A clean simple illustrated map of South India showing a river line from the Western Ghats flowing east through Karnataka and Tamil Nadu to the Bay of Bengal, with a few small tributary lines joining, educational infographic style, no readable text.", "காவிரி ≈ 800 கி.மீ. | தட்சிணக் கங்கை", "")]),
("calm, Karnataka and the border",
 [("கர்நாடகாவுல காவிரி மேல கிருஷ்ணராஜசாகர் அணை, சுருக்கமா கேஆர்எஸ், கபினி அணை இருக்கு. சிவசமுத்திரத்துல 1902ல நீர்மின் நிலையத்தைத் தொடங்கினாங்க. ஆசியாவோட முதல் பெரிய நீர்மின் நிலையங்கள்ல அதுவும் ஒண்ணு.",
   "A big stone dam with open gates and a wide reservoir in Karnataka at sunset, a gardens-lit side and calm water, cinematic.", "கேஆர்எஸ், கபினி அணைகள்", ""),
  ("அடுத்து தமிழ்நாட்டுக்குள்ள, ஒகேனக்கல் அருவியா விழுந்து காவிரி நுழையுது. இந்த எல்லையில பிலிகுண்டுலுங்கிற இடம் இருக்கு. கர்நாடகா எவ்வளவு தண்ணி திறந்து விட்டுச்சுன்னு இங்கதான் அளக்கிறாங்க. இந்தப் பேரை நினைவு வெச்சுக்கோங்க, கடைசியில தேவைப்படும்.",
   "The Hogenakkal falls: a wide river dividing into many rocky channels and falling over rocks, a round coracle boat on the water, spray and mist, bright daylight, cinematic.", "ஒகேனக்கல்: தமிழ்நாட்டின் நுழைவாயில்", ""),
  ("சேலம் மாவட்டத்துல மேட்டூர் அணை. 1934ல திறந்தாங்க. சுமார் 93 டிஎம்சி தண்ணி தேக்கலாம். டிஎம்சின்னா ஆயிரம் மில்லியன் கன அடி. தமிழ்நாட்டோட பெரிய அணைகள்ல ஒண்ணு, டெல்டா பாசனத்தோட உயிர்நாடி இதுதான்.",
   "A wide aerial-style view of the Mettur dam reservoir with a long straight stone dam wall and blue water, hills around, bright day, cinematic.", "மேட்டூர் அணை, 1934", "")]),
("amazed, Kallanai and the delta",
 [("மேட்டூர்ல இருந்து திருச்சி பக்கம் வர்ற காவிரி, ஸ்ரீரங்கம் தீவுப் பகுதியில ரெண்டா பிரியுது. ஒண்ணு காவிரி, இன்னொண்ணு கொள்ளிடம். அந்த இடத்துக்குப் பக்கத்துலதான் ஒரு அதிசயம் இருக்கு. கல்லணை.",
   "A calm aerial-style view of a river splitting into two branches around a long green island with a temple tower, soft morning light, cinematic.", "ஸ்ரீரங்கம்: காவிரி + கொள்ளிடம்", ""),
  ("கல்லணையை, கிராண்ட் அணைக்கட்டுன்னு ஆங்கிலத்துல சொல்றாங்க. பாரம்பரியமா இதை சோழ மன்னன் கரிகாலன் கட்டினதா சொல்றாங்க. கிட்டத்தட்ட 2000 வருஷம் பழமையான அணை, இன்னும் வேலை செய்யுது. 19ம் நூற்றாண்டுல ஆங்கிலேயப் பொறியாளர் ஆர்தர் காட்டன் இதைச் செப்பனிட்டு மேம்படுத்தினார். உலகத்துல இன்னும் பயன்பாட்டுல இருக்கற பழமையான அணைகள்ல இதுவும் ஒண்ணு.",
   "The ancient Kallanai stone dam across a wide river, huge dark stone blocks, water flowing over the weir, golden afternoon light, cinematic.", "கல்லணை ≈ 2000 ஆண்டுகள்", ""),
  ("அங்கிருந்து காவிரி பல கிளைகளா பிரிஞ்சு, தஞ்சாவூர், திருவாரூர், நாகப்பட்டினம் பகுதிகள்ல டெல்டாவை உருவாக்குது. இதைத்தான் தமிழ்நாட்டோட நெற்களஞ்சியம்னு சொல்றாங்க. கடைசியில பூம்புகார் பக்கத்துல கடல்ல கலக்குது. சங்க இலக்கியம் இந்த ஊரைக் காவிரிப்பூம்பட்டினம்னு கொண்டாடுது.",
   "A vast green Thanjavur delta landscape with canals, rice paddies, coconut palms and a tall temple tower in the distance, golden hour, cinematic.", "காவிரி டெல்டா: நெற்களஞ்சியம்", ""),
  ("டெல்டாவுல மூணு சாகுபடிப் பருவம் இருக்கு. குறுவை, ஜூன்ல தொடங்கும். சம்பா, சுமாரா ஆகஸ்ட்ல. தாளடி, அக்டோபர் நவம்பர்ல. மூணுக்குமே தண்ணி வேணும். அதனால மேட்டூர் தண்ணி எப்போ வருதுங்கிறது இங்க வாழ்க்கைக் கேள்வி.",
   "Farmers in a flooded green paddy field of the Cauvery delta transplanting seedlings in a line, reflective water, bright sky, cinematic.", "குறுவை | சம்பா | தாளடி", "")]),
("tense, the monsoon link",
 [("இப்போ ஆரம்பக் கேள்விக்கு வருவோம். காவிரியோட மேல்பகுதி, அதாவது குடகு, தென்மேற்குப் பருவமழையில தண்ணி பெறுது. ஆனா தமிழ்நாடு நேரடியா பெறுறது வடகிழக்குப் பருவமழை. அதனால ஜூன் முதல் செப்டம்பர் வரைக்கும் கர்நாடகா அணைகள் நிறையணும். அங்க இருந்து தண்ணி திறந்து விடப்பட்டாதான் மேட்டூருக்கு வரும். தென்மேற்கு மழை குறைஞ்சா, மேட்டூர் காலியாகிடும். இதுதான் சிக்கலோட வேர்.",
   "A split image: dark heavy rain clouds over green Western Ghats hills on the left, and a dry cracked river bed with a stranded boat on the right, dramatic contrast, cinematic.", "மேல்பகுதி மழை = மேட்டூர் தண்ணீர்", "")]),
("serious, the dispute",
 [("ஆறு ஒண்ணுதான். ஆனா உரிமை கொண்டாடுறவங்க பலர். இது இன்னைக்கு தொடங்கின பிரச்சினை இல்ல. 1892லயும் 1924லயும் அப்போதைய சென்னை மாகாணத்துக்கும் மைசூர் சமஸ்தானத்துக்கும் இடையில ஒப்பந்தங்கள் போட்டாங்க. 1924 ஒப்பந்தம் 50 வருஷத்துக்குச் செல்லும். அது 1974ல முடிஞ்சதும் பிரச்சினை பெரிசாச்சு.",
   "Two old paper agreements with wax seals lying on a wooden table beside an old map of the Madras Presidency and Mysore, warm candlelight, no readable text, cinematic.", "1892, 1924 ஒப்பந்தங்கள்", ""),
  ("பேச்சுவார்த்தையில தீர்வு வராததால 1990ல மத்திய அரசு காவிரி நடுவர் மன்றத்தை அமைச்சது. 2007 பிப்ரவரியில இறுதித் தீர்ப்பு வந்தது. தமிழ்நாட்டுக்கு 419 டிஎம்சி, கர்நாடகாவுக்கு 270, கேரளாவுக்கு 30, புதுச்சேரிக்கு 7. இந்த நாலு எண்ணையும் நினைவு வெச்சுக்கோங்க.",
   "A formal tribunal hall with a long bench and national flag, empty chairs and files stacked on the table, solemn light, no people shown, cinematic.", "2007: 419 | 270 | 30 | 7", ""),
  ("இதுக்கு எதிரா மாநிலங்கள் உச்சநீதிமன்றம் போனாங்க. 2018 பிப்ரவரி 16ம் தேதி உச்சநீதிமன்றம் தீர்ப்பு சொன்னது. பெங்களூரு குடிநீர் தேவையையும் நிலத்தடி நீரையும் கணக்குல எடுத்து, கர்நாடகாவோட பங்கை 14.75 டிஎம்சி கூட்டி, 284.75 டிஎம்சி ஆக்கிச்சு. தமிழ்நாட்டோட பங்கு 404.25 டிஎம்சி ஆச்சு.",
   "The Supreme Court building of India with its dome in soft evening light, calm and serious mood, no people, cinematic.", "2018: கர்நாடகா 284.75, தமிழ்நாடு 404.25", ""),
  ("தீர்ப்பை நடைமுறைப்படுத்த, 2018ல காவிரி நீர் மேலாண்மை ஆணையம் அமைக்கப்பட்டது. தண்ணி திறந்து விடறதைக் கண்காணிக்கிறது இதோட வேலை. ஆனாலும் மழை குறைஞ்ச வருஷங்கள்ல இன்னும் சிக்கல் வருது. ஏன்னா தண்ணியோட அளவு தீர்ப்புல இருக்கு, ஆனா மழை யாரோட கட்டுப்பாட்டுலயும் இல்ல.",
   "An officer's desk with a large river-basin map, a water-level gauge model and files, thoughtful mood, soft window light, no readable text, cinematic.", "காவிரி நீர் மேலாண்மை ஆணையம், 2018", "")]),
("warm, other rivers of Tamil Nadu",
 [("தேர்வுக்குக் காவிரி மட்டும் போதாது. தமிழ்நாட்டோட மற்ற ஆறுகளும் முக்கியம். வைகை, தேனி பக்கம் வருசநாடு மலையில பிறந்து, மதுரை வழியா பாக் நீரிணைப் பகுதியில கலக்குது. தாமிரபரணி, பொதிகை மலையில பிறந்து மன்னார் வளைகுடாவுல கலக்குது. இதைத் தமிழ்நாட்டுல ஆண்டு முழுக்க நீர் ஓடுற ஆறுன்னு சொல்றாங்க.",
   "A peaceful clear river flowing through green farmland with banana trees and a stone bridge at sunrise, hills in the back, cinematic.", "வைகை | தாமிரபரணி", ""),
  ("பாலாறு, தென்பெண்ணை, வெள்ளாறு இதெல்லாம் கிழக்கு நோக்கிப் பாய்ஞ்சு வங்காள விரிகுடாவுல கலக்குது. இந்த ஆறுகள்ல பெரும்பாலானவை மழையை நம்பி ஓடுற ஆறுகள். அதனாலதான் தமிழ்நாட்டுல ஏரிகளும் குளங்களும் இவ்வளவு முக்கியம்.",
   "A large traditional Tamil Nadu village tank (eri) full of water with a stone sluice and palm trees, calm evening, cinematic.", "மழை நம்பிய ஆறுகள்: ஏரிப் பாசனம்", "")]),
("calm, the close with exam points",
 [("தேர்வுக்கு நினைவு வெச்சுக்கோங்க. காவிரி தலைக்காவிரியில பிறந்து சுமார் 800 கிலோமீட்டர் ஓடுது. மேட்டூர் அணை 1934. கல்லணை சுமார் 2000 வருஷம். நடுவர் மன்றம் 1990, இறுதித் தீர்ப்பு 2007, உச்சநீதிமன்றம் 2018, ஆணையம் 2018. 2018 பங்கு: கர்நாடகா 284.75, தமிழ்நாடு 404.25, கேரளா 30, புதுச்சேரி 7.",
   "A teacher-style illustration: a clean chalkboard with a simple river line and a few dam symbols drawn, soft warm light, calm mood, no readable text.", "தேர்வுக்கு நினைவில் வைக்க", ""),
  ("நாளைக்கு இதே நேரம் இன்னொரு தலைப்போட வர்றேன். வீடியோ பிடிச்சிருந்தா லைக் பண்ணுங்க, சேனலை சப்ஸ்கிரைப் பண்ணுங்க.",
   "A warm friendly closing scene: a green paddy field of the Cauvery delta at golden hour with a calm canal and a rainbow, peaceful.", "நாளை சந்திப்போம்!", "")]),
]
out, scenes, n = [], [], 0
for feel, shots in G:
    scenes.append((n + 1, feel))
    for nar, scene, text, anim in shots:
        n += 1
        shot = {"n": n, "nar": nar, "scene": scene, "text": "" if anim else text}
        if anim:
            shot["anim"] = anim
        out.append(shot)
META = {
 "title": "காவிரி: ஒரு ஆறு, நூறு வருட சண்டை | Cauvery River Explained in Tamil | TNPSC Geography",
 "thumb_big": "காவிரி யாருக்கு சொந்தம்?", "thumb_sub": "காவிரி ஆறு | TNPSC Geography",
 "playlist": "TNPSC புவியியல் கதைகள் | Long Videos",
 "tags": ["TNPSC Geography", "geography tamil tnpsc", "tnpsc group 1 geography", "காவிரி ஆறு", "காவிரி நீர் பிரச்சினை", "Cauvery River in Tamil", "Cauvery water dispute", "Cauvery dispute Supreme Court 2018", "Mettur Dam", "Kallanai", "Cauvery delta", "Rivers of Tamil Nadu", "தமிழ்நாட்டு ஆறுகள்", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Bites"],
 "desc": """காவிரி ஆற்றின் முழு கதை: தலைக்காவிரியில் பிறப்பு, மேட்டூர் அணை, கல்லணை, டெல்டா, நூறு ஆண்டு நீர்ப் பகிர்வுப் பிரச்சினை, 2007 நடுவர் மன்றத் தீர்ப்பு, 2018 உச்சநீதிமன்றத் தீர்ப்பு. TNPSC புவியியல் தேர்வுக்கான எளிய தமிழ் விளக்கம்.

இந்த வீடியோவில்:
• காவிரியின் பிறப்பிடம் மற்றும் பயணம் (சுமார் 800 கி.மீ)
• மேட்டூர் அணை (1934) மற்றும் கல்லணை
• காவிரி டெல்டா: குறுவை, சம்பா, தாளடி
• 1892, 1924 ஒப்பந்தங்கள், 1990 நடுவர் மன்றம், 2007 இறுதித் தீர்ப்பு (419, 270, 30, 7 டிஎம்சி)
• 2018 உச்சநீதிமன்றத் தீர்ப்பு: கர்நாடகா 284.75, தமிழ்நாடு 404.25 டிஎம்சி; காவிரி நீர் மேலாண்மை ஆணையம்
• வைகை, தாமிரபரணி, பாலாறு மற்றும் பிற தமிழ்நாட்டு ஆறுகள்

TNPSC Group 1, 2, 4 தேர்வுக்கு பயனுள்ளது. தினமும் மாலை 6 மணிக்கு ஒரு புதிய TNPSC வீடியோ. SUBSCRIBE செய்யுங்கள்.

இந்த வீடியோவின் படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை.

#TNPSC #TNPSCGeography #Cauvery #காவிரி #TNPSCBites"""}
json.dump({"title": META["title"], "meta": META, "shots": out, "scenes": scenes, "anims": {}, "thumb": [1, 7, 12], "shorts": [],
           "thumb_gen": {"titles": [], "picks": [], "sources": [], "queries": ["Mettur dam Tamil Nadu", "Kallanai dam Tiruchirappalli", "Cauvery delta paddy field"],
                         "prompt": "Create a YouTube thumbnail, 16:9, high click-through, cinematic. Left: a dry cracked river bed with a stranded boat and a worried farmer silhouette. Right: the same river full and flowing through green paddy fields of the Tamil Nadu delta. A bold white lightning crack splits the two halves. Big bold outlined yellow Tamil headline exactly: காவிரி யாருக்கு சொந்தம்? and a small red tag: TNPSC புவியியல்"},
           "exam_cards": ["காவிரி: தலைக்காவிரி (குடகு, பிரம்மகிரி மலை) முதல் சுமார் 800 கி.மீ; தட்சிணக் கங்கை; பூம்புகார் அருகே கடலில் கலக்கிறது.",
                          "மேட்டூர் அணை (சேலம்) 1934, சுமார் 93 டிஎம்சி. கல்லணை சுமார் 2000 ஆண்டுகள் பழமை; ஆர்தர் காட்டன் மேம்படுத்தினார்.",
                          "1892, 1924 ஒப்பந்தங்கள் (சென்னை மாகாணம்–மைசூர்). நடுவர் மன்றம் 1990; இறுதித் தீர்ப்பு 2007: த.நா 419, கர்நாடகா 270, கேரளா 30, புதுச்சேரி 7 டிஎம்சி.",
                          "உச்சநீதிமன்றம் 16 பிப்ரவரி 2018: கர்நாடகா 284.75, தமிழ்நாடு 404.25 டிஎம்சி. காவிரி நீர் மேலாண்மை ஆணையம் 2018.",
                          "டெல்டா பருவங்கள்: குறுவை (ஜூன்), சம்பா (ஆகஸ்ட்), தாளடி (அக்–நவ்). ஆண்டு முழுக்க ஓடும் ஆறு: தாமிரபரணி."]},
          open("tools/story/d002.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(n, "shots", sum(len(s["nar"]) for s in out), "chars ->", round(sum(len(s["nar"]) for s in out) * 0.1116), "s")
