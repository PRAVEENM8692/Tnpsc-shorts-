# Builds tools/story/d001.json: daily Long video 1 - Geography (syllabus unit 3): the Indian monsoon, why Tamil Nadu gets its main rain from the NORTH-EAST monsoon.
# Facts used (general geography, IMD): word "monsoon" from Arabic "mausim" (season); SW monsoon June-Sept, onset over Kerala normally about 1 June; Western Ghats windward side wet, Tamil Nadu in the rain shadow;
# Mawsynram (Khasi hills, Meghalaya) among the wettest places on Earth; withdrawal (retreating monsoon) Oct-Nov; NE monsoon Oct-Dec, IMD normal ~44 cm over Tamil Nadu (excl. extreme south), its main rainy season;
# Bay of Bengal cyclones Oct-Dec; Chennai floods Dec 2015; four IMD seasons; western disturbances bring winter rain to the north-west; mango showers, Kalbaisakhi, Loo.
import json
G = [
("curious and gripping, the hook",
 [("ஜூன் 1. கேரளாவுல மழை கொட்டுது. அதே நாள் சென்னையில வெயில் கொளுத்துது. ஒரே நாடு, ஒரே மழைக்காலம், ஆனா ஏன் தமிழ்நாடு மட்டும் காத்திருக்கு? இந்த ஒரு கேள்விக்குள்ளதான் இந்தியாவோட மொத்த பருவமழை கதையும் இருக்கு.",
   "Split view: lush green Kerala coast with heavy monsoon rain and dark clouds on the left, a dry sunny Chennai street with a hot sky on the right, dramatic contrast, cinematic.", "கேரளாவில் மழை, சென்னையில் வெயில்?", ""),
  ("'மான்சூன்'ங்கிற வார்த்தை அரபு மொழியோட 'மௌசிம்' அப்படிங்கிற சொல்லிலிருந்து வந்தது. அதுக்கு அர்த்தம் பருவம். அரபு வியாபாரிகள் கப்பல்ல பயணம் செய்யும்போது, காத்து திசை மாறுறதை கவனிச்சாங்க. அந்தக் காத்துதான் இந்தியாவை உயிரோட வெச்சிருக்கு.",
   "An ancient Arab wooden sailing ship (dhow) with a big triangular sail crossing the Arabian Sea at sunrise, the wind filling the sail, golden light, old-world painting style.", "மான்சூன் = மௌசிம் = பருவம்", "")]),
("clear and explaining, how it works",
 [("இது எப்படி நடக்குது? கோடையில வட இந்தியா கொதிக்குது, காத்து மேல எழும்பிடுது, அங்க குறைந்த காற்றழுத்தம் உருவாகுது. அப்போ இந்தியப் பெருங்கடல்ல இருக்கற காற்றழுத்தம் அதிகமா இருக்கு. காத்து எப்பவும் அதிகத்திலிருந்து குறைவை நோக்கிதான் போகும். அதனால கடல்ல இருந்து தென்மேற்கு திசையில ஈரக்காத்து நிலத்துக்குள்ள பாயுது.",
   "A simple clear illustrated map of India: a hot red zone over north-west India, cool blue sea at the south, big white arrows of moist wind sweeping from the south-west ocean onto land, clean educational infographic style.", "வெப்பம் → காற்றழுத்தம் → ஈரக்காற்று", ""),
  ("இதுதான் தென்மேற்குப் பருவமழை. ஜூன் முதல் செப்டம்பர் வரை. இதோட தொடக்கம் கேரளாதான். பொதுவா ஜூன் 1-ஆம் தேதிக்கு சுற்றி கேரளக் கரையைத் தொடும். அதுக்கு முன்னாடி கேரளா, கர்நாடகாவுல சின்ன சின்ன மழை வரும், அதுக்கு பேரு மாம்பழ மழை. மாம்பழம் பழுக்க உதவுறதால அந்தப் பேரு.",
   "Dark monsoon clouds rolling over the Kerala coast and coconut palms, a fisherman's boat on the shore, first heavy raindrops, ripe mangoes hanging on a tree in the foreground, cinematic.", "தென்மேற்குப் பருவமழை: ஜூன்–செப்டம்பர்", ""),
  ("கோடைக்காலத்துலயும் சின்ன சின்ன மழை உண்டு. வட இந்தியாவுல மதிய வெயில்ல வீசுற கொளுத்தும் சூடான காத்துக்கு பேரு லூ. மேற்கு வங்காளத்துல மாலை நேரத்துல திடீர்னு வர்ற புயல் மழைக்கு பேரு கால்பைசாகி.",
   "A dark thunderstorm cloud gathering fast over a flat West Bengal village in the evening, dust and wind bending the trees, dramatic sky, cinematic.", "கோடையின் புயல் மழை: கால்பைசாகி", "")]),
("surprising, the Western Ghats",
 [("இப்போ தமிழ்நாட்டுக்கு வருவோம். மேற்குத் தொடர்ச்சி மலை இந்தக் காத்தை வழியிலேயே மறிக்குது. காத்து மலையில ஏறி குளிர்ந்து, மேற்குப் பக்கம் கேரளா, கர்நாடகா கரையில எல்லா மழையையும் கொட்டிடுது. மலையைத் தாண்டி கிழக்கு பக்கம் வரும்போது, காத்துல ஈரம் மிச்சமில்ல. தமிழ்நாடு மழை மறைவுப் பகுதியில இருக்கு. அதனாலதான் சென்னையில வெயில்.",
   "Side-view cross-section illustration of the Western Ghats mountains: moist clouds hitting the western slope with heavy rain, a dry sunny plain on the eastern side, labels-free clean educational diagram style.", "மழை மறைவுப் பகுதி", ""),
  ("ஆனா இதுல ஒரு விதிவிலக்கு இருக்கு. மலைக்கு ரொம்ப நெருக்கமா இருக்கற நீலகிரி, வால்பாறை மாதிரி பகுதிகள்ல தென்மேற்குப் பருவமழையும் நல்லாவே பெய்யும். கன்னியாகுமரிக்கும் ரெண்டு பருவமழையும் ஓரளவு கிடைக்கும். அதனால தமிழ்நாட்டுல எல்லா இடமும் ஒரே மாதிரி இல்ல.",
   "Misty Nilgiri hills with green tea gardens and a winding road in light monsoon rain, layered green mountains, cinematic.", "நீலகிரி, வால்பாறை: தென்மேற்கு மழை", "")]),
("amazed, Mawsynram",
 [("அதே தென்மேற்குக் காத்து இந்தியாவோட வடகிழக்குல என்ன செய்யுதுன்னு பாருங்க. மேகாலயாவுல காசி மலைகள். இங்க இருக்கற மௌசின்ராம் உலகத்துலயே அதிக மழை பெய்யற இடங்கள்ல ஒண்ணு. வங்காள விரிகுடாவிலிருந்து வர்ற ஈரக்காத்து, ஒரு புனல் மாதிரி இந்த மலைகளுக்குள்ள தள்ளப்படுது. அதனால வருஷத்துக்கு பத்தாயிரம் மில்லிமீட்டருக்கும் மேல மழை.",
   "Dense green hills of Meghalaya with waterfalls, thick low clouds, heavy rain, a local woman in a woven bamboo rain shield (knup) walking a misty path, cinematic.", "மௌசின்ராம், மேகாலயா", "")]),
("calm, the retreat",
 [("செப்டம்பர் கடைசியில இந்த மழை வடக்கிலிருந்து பின்வாங்க ஆரம்பிக்கும். இதுக்கு பின்வாங்கும் பருவமழைன்னு பேரு. அக்டோபர், நவம்பர். அப்போ வானம் தெளிவாகும், ஈரப்பதம் அதிகமா இருக்கும், பகல்ல கடுமையான வெயில். இதைத்தான் அக்டோபர் வெப்பம்னு சொல்வாங்க.",
   "A hot clear-blue October sky over paddy fields and a village, the last monsoon clouds drifting away towards the north, humid golden haze, cinematic.", "பின்வாங்கும் பருவமழை: அக்டோபர்–நவம்பர்", "")]),
("dramatic, the north-east monsoon",
 [("இப்போதான் நம்ம கதையோட முக்கிய கட்டம். அக்டோபருக்குப் பிறகு காத்து திசை மாறுது. இந்த முறை வடகிழக்கிலிருந்து வீசுது. வங்காள விரிகுடா மேல பயணம் பண்ணி, ஈரத்தை எடுத்துகிட்டு, நேரா தமிழ்நாட்டுக் கடற்கரையைத் தாக்குது. இதுதான் வடகிழக்குப் பருவமழை. அக்டோபர் முதல் டிசம்பர் வரை.",
   "Dark heavy clouds rolling in from the Bay of Bengal towards the Tamil Nadu coast, rough sea, waves hitting the Marina beach shore, wind-bent palm trees, dramatic stormy light.", "வடகிழக்குப் பருவமழை: அக்டோபர்–டிசம்பர்", ""),
  ("வானிலை ஆய்வு மையத்தோட கணக்குப்படி, தமிழ்நாட்டுக்கு இந்தப் பருவத்தோட இயல்பான மழை சுமார் 44 சென்டிமீட்டர். தமிழ்நாட்டோட மிக முக்கியமான மழைக்காலம் இதுதான். ஏரி, குளம், விவசாயம், குடிநீர்... எல்லாமே இந்த மழையை நம்பிதான் இருக்கு.",
   "A full Tamil Nadu village lake filled with water after rain, farmers in a green paddy field, happy mood, clouds clearing, golden evening light, cinematic.", "இயல்பான மழை ≈ 44 செ.மீ.", ""),
  ("தமிழ்நாட்டோட ஆண்டு மழையில கிட்டத்தட்ட பாதி, அதாவது சுமார் 48 சதவீதம், இந்த வடகிழக்குப் பருவமழையிலதான் கிடைக்குது. அதனாலதான் தமிழ்ல ஐப்பசி அடைமழை, கார்த்திகை கனமழைன்னு சொல்வாங்க. அந்த மாசங்கள்ல விடாம மழை பெய்யும்னு நம்ம முன்னோர்கள் கவனிச்சு வெச்சிருக்காங்க.",
   "A traditional Tamil village street in heavy continuous rain, people holding umbrellas and palm-leaf rain covers, wet earthen roads, tile-roofed houses, grey sky, nostalgic cinematic.", "ஐப்பசி அடைமழை", "")]),
("tense, cyclones and floods",
 [("ஆனா இந்தப் பருவம் ஆபத்தும் கொண்டு வரும். அக்டோபர் முதல் டிசம்பர் வரை வங்காள விரிகுடாவுல புயல்கள் உருவாகுற காலமும் இதுதான். ஒரு தாழ்வு அழுத்தம் புயலா மாறினா, ஒரே நாள்ல ஒரு மாசம் மழை கொட்டும்.",
   "A satellite-style view of a swirling cyclone over the Bay of Bengal heading towards the Indian coast at night, dramatic, clean illustration.", "புயல்களின் காலம்", ""),
  ("2015 டிசம்பர் ஆரம்பத்துல சென்னை அதை நேரா அனுபவிச்சது. தொடர் கனமழையால சாலைகள் ஆறுகளா மாறுச்சு, பல நாள் நகரமே தண்ணிக்குள்ள. அதுக்குப் பிறகுதான் சென்னை மக்கள் வடிகால், ஏரிகள், ஆக்கிரமிப்புன்னு யோசிக்க ஆரம்பிச்சாங்க.",
   "A flooded Chennai street with water up to knee level, a small boat and people wading carrying belongings, grey rainy sky, realistic documentary style, no text.", "சென்னை வெள்ளம், டிசம்பர் 2015", "")]),
("serious, why it matters",
 [  ("இந்த மழை ஏன் இவ்வளவு முக்கியம்? இந்தியாவோட விளைநிலத்துல கிட்டத்தட்ட பாதி, இன்னும் மழையை நம்பிதான் இருக்கு. நெல், கரும்பு, பருத்தி எல்லாமே பருவமழை நேரத்தை பொறுத்து விதைக்கப்படுது. மழை தவறினா விளைச்சலும், விலைவாசியும் பாதிக்கப்படும்.",
   "Indian farmers transplanting paddy seedlings in a flooded green field with a heavy monsoon sky above, bullocks and a tractor, golden light, cinematic.", "மழை = விவசாயம்", "")]),
("clear, four seasons and the north",
 [("இந்திய வானிலை ஆய்வு மையம் இந்திய ஆண்டை நாலு பருவமா பிரிக்குது. குளிர்காலம், ஜனவரி, பிப்ரவரி. கோடைக்காலம், மார்ச் முதல் மே. தென்மேற்குப் பருவமழை, ஜூன் முதல் செப்டம்பர். பின்வாங்கும் பருவமழை, அக்டோபர், நவம்பர்.",
   "A clean four-panel illustration of India's four seasons: a foggy winter morning, a hot summer sun over dry land, heavy monsoon rain, and a golden retreating-monsoon autumn sky, consistent flat style.", "இந்தியாவின் 4 பருவங்கள்", "")]),
("warm, what decides a good monsoon",
 [("மழை நல்லா வருமா இல்லையான்னு எது முடிவு பண்ணுது? பசிபிக் பெருங்கடல்ல எல் நினோ உருவானா பொதுவா இந்தியாவுல தென்மேற்குப் பருவமழை குறையும். லா நினா வந்தா மழை நல்லா இருக்கும். இந்தியப் பெருங்கடல்ல உள்ள வெப்ப வேறுபாட்டுக்கும் பங்கு இருக்கு.",
   "A simple educational globe-style illustration showing warm Pacific Ocean water and arrows of wind affecting rainclouds towards India, clean infographic style, no text.", "எல் நினோ ↔ லா நினா", "")]),
("calm, the close with exam points",
 [("தேர்வுக்கு நினைவு வெச்சுக்கோங்க. மான்சூன் அரபு மௌசிம் சொல்லிலிருந்து வந்தது. தென்மேற்குப் பருவமழை ஜூன் முதல் செப்டம்பர், கேரளாவுல தொடக்கம். மேற்குத் தொடர்ச்சி மலையால தமிழ்நாடு மழை மறைவுப் பகுதி. வடகிழக்குப் பருவமழை அக்டோபர் முதல் டிசம்பர். அதுதான் தமிழ்நாட்டோட முக்கிய மழை, இயல்பா சுமார் 44 சென்டிமீட்டர்.",
   "A teacher-style illustration: a clean chalkboard with a simple map of India and four small rain-arrows drawn, soft warm light, calm mood, no readable text.", "தேர்வுக்கு நினைவில் வைக்க", ""),
  ("நாளைக்கு இதே நேரம் இன்னொரு தலைப்போட வர்றேன். வீடியோ பிடிச்சிருந்தா லைக் பண்ணுங்க, சேனலை சப்ஸ்கிரைப் பண்ணுங்க, உங்க கருத்தை கமெண்ட்ல சொல்லுங்க.",
   "A warm friendly closing scene: a Tamil Nadu village lake at golden hour with a rainbow after rain, peaceful.", "நாளை சந்திப்போம்!", "")]),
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
def first(prefix):
    return next(s["n"] for s in out if s["nar"].startswith(prefix))
META = {
 "title": "சென்னைக்கு மழை எப்போது? Indian Monsoon Explained in Tamil | TNPSC Geography",
 "thumb_big": "சென்னைக்கு மழை எப்போது?", "thumb_sub": "இந்திய பருவமழை | TNPSC Geography",
 "playlist": "TNPSC புவியியல் கதைகள் | Long Videos",
 "tags": ["TNPSC Geography", "geography tamil tnpsc", "tnpsc group 1 geography", "இந்திய பருவமழை", "வடகிழக்கு பருவமழை", "தென்மேற்கு பருவமழை", "Indian Monsoon in Tamil", "Northeast Monsoon Tamil Nadu", "Southwest Monsoon", "Western Ghats rain shadow", "Mawsynram", "Chennai floods 2015", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Bites"],
 "desc": """இந்தியப் பருவமழை முழு கதை: கேரளாவில் மழை கொட்டும் நாளில் சென்னையில் ஏன் வெயில்? தமிழ்நாட்டின் முக்கிய மழை ஏன் வடகிழக்குப் பருவமழை? TNPSC புவியியல் (அலகு 3) தேர்வுக்கான எளிய தமிழ் விளக்கம்.

இந்த வீடியோவில்:
• மான்சூன் என்ற சொல்லின் பிறப்பு (அரபு 'மௌசிம்')
• தென்மேற்குப் பருவமழை: ஜூன் முதல் செப்டம்பர், கேரளாவில் தொடக்கம்
• மேற்குத் தொடர்ச்சி மலை மற்றும் மழை மறைவுப் பகுதி, மௌசின்ராம்
• பின்வாங்கும் பருவமழை, வடகிழக்குப் பருவமழை (அக்டோபர்–டிசம்பர்), தமிழ்நாட்டின் இயல்பு மழை சுமார் 44 செ.மீ (வானிலை ஆய்வு மையம்)
• புயல்கள், சென்னை வெள்ளம் 2015, இந்தியாவின் 4 பருவங்கள், எல் நினோ

TNPSC Group 1, 2, 4 தேர்வுக்கு பயனுள்ளது. தினமும் மாலை 6 மணிக்கு ஒரு புதிய TNPSC வீடியோ. SUBSCRIBE செய்யுங்கள்.

இந்த வீடியோவின் படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை.

#TNPSC #TNPSCGeography #IndianMonsoon #வடகிழக்குபருவமழை #TNPSCBites"""}
json.dump({"title": META["title"], "meta": META, "shots": out, "scenes": scenes, "anims": {}, "thumb": [1, 7, 12], "shorts": [],
           "thumb_gen": {"titles": [], "picks": [], "sources": ["https://earthobservatory.nasa.gov/images/145460/heavy-monsoon-rains-flood-south-asia", "https://earthobservatory.nasa.gov/images/92638/a-flood-for-the-century-in-india"], "queries": ["Kerala monsoon rain coast", "Marina beach Chennai summer"],
                         "prompt": "Create a YouTube thumbnail, 16:9, high click-through, cinematic. Left: a lush green Kerala coast under heavy monsoon rain with dark clouds. Right: a dry sunny Chennai street under a hot sky. A bold white zigzag crack splits the two halves. Big bold outlined yellow Tamil headline exactly: சென்னைக்கு மழை எப்போது? and a small red tag: TNPSC இந்திய பருவமழை"},
           "exam_cards": ["மான்சூன் = அரபு 'மௌசிம்' (பருவம்). தென்மேற்குப் பருவமழை: ஜூன்–செப்டம்பர்; கேரளாவில் தொடக்கம் (சுமார் ஜூன் 1).",
                          "மேற்குத் தொடர்ச்சி மலை: மழை மறைவுப் பகுதி = தமிழ்நாடு. மௌசின்ராம் (மேகாலயா) = உலகின் மிக ஈரமான இடங்களில் ஒன்று.",
                          "பின்வாங்கும் பருவமழை: அக்டோபர்–நவம்பர். வடகிழக்குப் பருவமழை: அக்டோபர்–டிசம்பர், தமிழ்நாட்டின் முக்கிய மழை (இயல்பு சுமார் 44 செ.மீ).",
                          "IMD 4 பருவங்கள்: குளிர்காலம் (ஜன–பிப்), கோடை (மார்–மே), தென்மேற்கு மழை (ஜூன்–செப்), பின்வாங்கும் மழை (அக்–நவ்).",
                          "எல் நினோ: மழை குறையும்; லா நினா: மழை அதிகம்."]},
          open("tools/story/d001.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(n, "shots", sum(len(s["nar"]) for s in out), "chars ->", round(sum(len(s["nar"]) for s in out) * 0.1116), "s")
