# Builds tools/story/d010.json: daily Long video 10 - Geography: Cauvery river (origin, course, tributaries, Kallanai, Mettur, delta, water dispute, SC 2018 verdict).
# Facts: source Talakaveri, Brahmagiri hills, Kodagu (Karnataka); flows Karnataka -> Tamil Nadu -> Bay of Bengal, Karaikal (Puducherry) gets share; length ~800 km;
# tributaries Hemavati, Kabini, Bhavani, Amaravathi, Noyyal; islands Srirangapatna, Sivasamudram, Srirangam; Hogenakkal falls; Kallanai (Grand Anicut) Karikala Chola ~2nd c. CE;
# Mettur dam (Stanley Reservoir) built 1925-1934; Tribunal set up 1990, final award Feb 2007 (TN 419, Karnataka 270, Kerala 30, Puducherry 7 = 726 TMC);
# SC verdict 16 Feb 2018: TN 404.25, Karnataka 284.75 (14.75 TMC more), Kerala 30, Puducherry 7; Cauvery Water Management Authority formed June 2018.
import json
S = [
("ஆடி பதினெட்டு அன்னைக்கு ஆத்தங்கரையில மக்கள் கூடி, ஆடிப்பெருக்குன்னு காவிரித் தாயை வணங்குவாங்க. தமிழ்நாட்டோட வாழ்க்கையே இந்த ஆத்துத் தண்ணியை நம்பித்தான் இருக்கு. ஆனா இந்த நதி நம்ம மாநிலத்துல பிறக்கலை. அப்படின்னா இது எங்க பிறந்தது, எப்படி நம்ம வயலுக்கு வருது, ஏன் இதைப் பத்தி இவ்வளவு சண்டை? இன்னைக்கு காவிரி நதியோட முழுக் கதையைப் பார்க்கலாம்.",
 "A Tamil Nadu riverbank at sunrise during Aadi Perukku festival, women offering flowers and lamps to the flowing Cauvery river, golden light, realistic, faces soft, no readable text.", "காவிரி யாருக்கு சொந்தம்?"),
("காவிரி பிறக்கிற இடம் கர்நாடகாவுல இருக்கிற குடகு மாவட்டம். மேற்குத் தொடர்ச்சி மலையில இருக்கிற பிரம்மகிரி மலையில, தலைக்காவிரின்னு ஒரு இடம். அங்க ஒரு சின்ன ஊற்றுலதான் இது தொடங்குது. அங்க இருந்து கிழக்கு நோக்கிப் பாய்ஞ்சு, சுமார் எண்ணூறு கிலோமீட்டர் தூரம் பயணம் பண்ணி, வங்காள விரிகுடா கடல்ல கலக்குது. இதனாலதான் இதை தட்சிண கங்கைன்னு சொல்றாங்க.",
 "A misty green hill in the Western Ghats with a small spring flowing from a stone tank, coffee plantations around, early morning light, realistic, no readable text.", "தலைக்காவிரி - குடகு"),
("பயணத்துல பல துணை ஆறுகள் காவிரியோட சேருது. கர்நாடகாவுல ஹேமாவதி, கபினி. தமிழ்நாட்டுல பவானி, அமராவதி, நொய்யல். பவானி ஆறு கிளம்புறது கேரளாவுல இருந்து. அதனால காவிரியில கர்நாடகா, கேரளா, தமிழ்நாடு, புதுச்சேரி நாலு மாநிலத்துக்கும் உரிமை இருக்கு. தேர்வுல துணை ஆறுகள் பட்டியலை அடிக்கடி கேட்பாங்க. கபினி, ஹேமாவதி பேரை நினைவு வச்சுக்கோங்க.",
 "A map-style illustration of a river with several smaller rivers joining it, four coloured regions around it for four states, bright educational style, no readable text.", "நாலு மாநிலம், ஒரு நதி"),
("காவிரி நடுவுல சில அழகான தீவுகளையும் உருவாக்குது. கர்நாடகாவுல ஸ்ரீரங்கப்பட்டினம், சிவசமுத்திரம். தமிழ்நாட்டுல திருச்சிக்குப் பக்கத்துல ஸ்ரீரங்கம் தீவு. சிவசமுத்திரத்துல ஆசியாவுலயே பழமையான நீர்மின் நிலையங்கள்ள ஒண்ணு இருக்கு. தமிழ்நாட்டுக்குள்ள நுழையும்போது ஒகேனக்கல் அருவியா விழுது. அங்க பரிசல் சவாரி ரொம்பப் பிரபலம்.",
 "Coracle boats on a wide rocky waterfall region with white water falling, Hogenakkal style cascades, misty spray and sunlight, realistic, faces soft, no readable text.", "ஒகேனக்கல் அருவி"),
("இப்போ தமிழ்நாட்டுக்குள்ள வருவோம். சேலம் மாவட்டத்துல மேட்டூர் அணை இருக்கு. இதைக் கட்டுற பணி 1925ல தொடங்கி 1934ல முடிஞ்சது. இதோட நீர்த்தேக்கத்துக்கு ஸ்டான்லி நீர்த்தேக்கம்ன்னு பேரு. இந்த அணைதான் டெல்டா பகுதி விவசாயத்துக்கு தண்ணி திறக்கிற அடிப்படை. ஜூன் பன்னிரண்டாம் தேதி மேட்டூர்ல தண்ணி திறக்கிற வழக்கம் இருக்கு. அதுக்குப் பிறகுதான் குறுவை சாகுபடி தொடங்கும்.",
 "A massive concrete dam with water gates opening and a strong stream of water flowing down, farmers watching from the bank, bright sunlight, realistic, faces soft, no readable text.", "மேட்டூர் அணை - 1934"),
("இதை விட பழமையான ஒண்ணு இருக்கு. கல்லணை. திருச்சிக்குப் பக்கத்துல காவிரியில இருக்கிற இந்த அணையைக் கரிகாலச் சோழன் கட்டினார்னு சொல்றாங்க. சுமார் ரெண்டாம் நூற்றாண்டுன்னு கணக்கு. இன்னைக்கும் இது வேலை செய்யுது. அதனாலதான் இது உலகத்துல இன்னும் பயன்பாட்டுல இருக்கிற பழமையான அணைகள்ள ஒண்ணுன்னு பேசப்படுது. கற்களை எப்படி அடுக்கினா ஆத்தோட வேகத்தைத் தாங்கும்னு அந்தக் காலத்து பொறியாளர்களுக்கு தெரிஞ்சிருக்கு.",
 "An ancient stone dam across a wide river with water flowing over carefully laid large stones, a Chola king statue silhouette on the bank, golden evening light, realistic, no readable text.", "கல்லணை - கரிகாலன்"),
("காவிரி கடலுக்குப் போற இடத்துல அது பல கிளைகளா பிரியுது. கொள்ளிடம் அதுல ஒரு முக்கியமான கிளை. இந்த முழுப் பகுதிக்கும் டெல்டான்னு பேரு. தஞ்சாவூர், திருவாரூர், நாகப்பட்டினம் மாவட்டங்கள் இதுல வருது. செழிப்பான வண்டல் மண். இதனாலதான் தஞ்சாவூரை தமிழ்நாட்டோட நெற்களஞ்சியம்னு சொல்றாங்க. புதுச்சேரியோட காரைக்காலும் இந்தப் பகுதியிலதான் இருக்கு.",
 "A lush green paddy field delta landscape with many small canals, a farmer in a white dhoti walking along a bund at sunrise, golden mist, realistic, faces soft, no readable text.", "நெற்களஞ்சியம் - டெல்டா"),
("இனி சண்டையோட கதைக்கு வருவோம். மைசூர் அரசுக்கும் சென்னை மாகாணத்துக்கும் 1892, 1924ல ஒப்பந்தங்கள் போட்டாங்க. அந்த ஒப்பந்தங்கள் முடிஞ்ச பிறகு தண்ணியை எப்படிப் பிரிக்கிறதுங்கிறதுல மாநிலங்களுக்குள்ள முரண்பாடு வந்தது. அதுக்குப் பிறகு 1990ல காவிரி நடுவர் மன்றம் அமைக்கப்பட்டது. நீண்ட விசாரணை நடந்தது, அதுக்கப்புறம்தான் 2007 பிப்ரவரியில் இறுதித் தீர்ப்பு வந்தது.",
 "A courtroom-style illustration with a long table, thick files, and a river flowing across a map on the wall, serious mood, soft light, faces soft, no readable text.", "நடுவர் மன்றம் 1990"),
("2007 தீர்ப்புப்படி, மொத்தம் எழுநூற்று இருபத்தாறு டிஎம்சி தண்ணியை பிரிச்சாங்க. தமிழ்நாட்டுக்கு நானூற்றுப் பத்தொன்பது, கர்நாடகாவுக்கு இருநூற்று எழுபது, கேரளாவுக்கு முப்பது, புதுச்சேரிக்கு ஏழு டிஎம்சி. இந்த எண்களை அப்படியே நினைவு வச்சுக்கோங்க. தேர்வுல இதை அப்படியே கேட்க வாய்ப்பிருக்கு. ஆனா இந்த தீர்ப்பை எந்த மாநிலமும் முழுசா ஏத்துக்கலை. அதனால உச்ச நீதிமன்றத்துக்குப் போனாங்க.",
 "A large balance scale with water jugs of different sizes on each side, four coloured jugs for four states, calm educational illustration, no readable text.", "726 TMC பங்கீடு"),
("2018 பிப்ரவரி 16ம் தேதி உச்ச நீதிமன்றம் தீர்ப்பு சொன்னது. இதுல தமிழ்நாட்டுக்கு ஒதுக்கீடு பதினான்கு புள்ளி ஏழு அஞ்சு டிஎம்சி குறைஞ்சு, நானூற்று நாலு புள்ளி இரண்டு அஞ்சு டிஎம்சி ஆனது. கர்நாடகாவுக்கு அதே அளவு கூடுதலா கிடைச்சு, இருநூற்று எண்பத்து நாலு புள்ளி ஏழு அஞ்சு ஆனது. கேரளா முப்பது, புதுச்சேரி ஏழு அப்படியே இருந்துச்சு. பிலிகுண்டுலுவுல தமிழ்நாட்டுக்கு கிடைக்க வேண்டிய தண்ணி நூற்று எழுபத்தேழு புள்ளி இரண்டு அஞ்சு டிஎம்சின்னு தீர்ப்பு சொல்லுச்சு.",
 "The grand Supreme Court building with large scales of justice in the foreground and a river map projected on a wall, dramatic daylight, no readable text.", "உச்ச நீதிமன்றம் 2018"),
("அதே 2018 ஜூன் மாசம் காவிரி நீர் மேலாண்மை ஆணையம் அமைக்கப்பட்டது. இதுதான் தண்ணி பங்கீட்டை கண்காணிக்கிற அமைப்பு. காவிரி நீர் ஒழுங்காற்றுக் குழுவும் அதோட சேர்ந்து வேலை செய்யுது. மழை நல்லா பெஞ்ச வருஷம் பிரச்சினை பெரிசா தெரியாது. மழை குறைஞ்ச வருஷம்னா மேட்டூர்ல தண்ணி குறைஞ்சு, டெல்டா விவசாயிகள் கவலைப்படுறாங்க. அதனால இது எப்பவும் அரசியல் பேச்சுக்கும் வந்துடுது.",
 "Farmers standing in a dry cracked field in the Cauvery delta looking at the empty canal, then a faint hope of rain clouds on the horizon, serious mood, realistic, faces soft, no readable text.", "மழை குறைஞ்சா பிரச்சினை"),
("இன்னொரு கோணமும் இருக்கு. காவிரியை நம்பி பல நகரங்களோட குடிநீரும் இருக்கு. பெங்களூர், மைசூர், சேலம், திருச்சி, தஞ்சாவூர், புதுக்கோட்டை, இன்னும் பல ஊர்கள் இந்த ஆத்துத் தண்ணியைத்தான் குடிக்குது. விவசாயம், குடிநீர், மின்சாரம் மூணுமே இந்த நதியை நம்பியிருக்கு. அதனால தண்ணியைப் பங்கு போடும்போது எல்லார் தேவையும் சேர்த்து யோசிக்கணும்.",
 "A busy city waterworks with large pipes and a woman filling a pot from a public tap in a Tamil Nadu town, warm light, realistic, faces soft, no readable text.", "குடிநீர் + விவசாயம் + மின்சாரம்"),
("தேர்வுக்கு முக்கியமானதை சொல்லிடறேன். காவிரி பிறப்பிடம் தலைக்காவிரி, பிரம்மகிரி மலை, குடகு. நீளம் சுமார் எண்ணூறு கிலோமீட்டர். துணை ஆறுகள் ஹேமாவதி, கபினி, பவானி, அமராவதி, நொய்யல். மேட்டூர் அணை 1934. கல்லணை கரிகாலன். நடுவர் மன்றம் 1990, இறுதித் தீர்ப்பு 2007. உச்ச நீதிமன்றம் 2018 பிப்ரவரி 16. தமிழ்நாட்டுக்கு நானூற்று நாலு புள்ளி இரண்டு அஞ்சு டிஎம்சி. ஆணையம் 2018 ஜூன். இந்த வரிசையை ஒரு தடவை சத்தமா சொல்லிப் பாருங்க. நாளைக்கு இன்னொரு தலைப்போட வர்றேன். வீடியோ பிடிச்சிருந்தா லைக் பண்ணுங்க, சேனலை சப்ஸ்கிரைப் பண்ணுங்க.",
 "A teacher-style illustration: a clean chalkboard with a simple river drawn in chalk, small dots for dam and delta and a year timeline, soft warm light, calm mood, no readable text.", "தேர்வுக்கு நினைவில்"),
]
tot=sum(len(s[0]) for s in S)
out=[{"n":i,"nar":nar,"scene":scene,"text":text} for i,(nar,scene,text) in enumerate(S,1)]
scenes=[(1,"curious, the hook"),(2,"clear, the origin"),(3,"clear, tributaries"),(5,"proud, Mettur"),(6,"proud, Kallanai"),(7,"warm, the delta"),(8,"serious, the dispute"),(10,"serious, the Supreme Court"),(11,"calm, the authority"),(13,"calm, exam points")]
META = {
 "title": "Cauvery River Tamil 🌊 காவிரி நதி கதை: தலைக்காவிரி முதல் உச்ச நீதிமன்றம் வரை | TNPSC Geography",
 "thumb_big": "காவிரி யாருக்கு சொந்தம்?", "thumb_sub": "காவிரி கதை | TNPSC",
 "playlist": "TNPSC நடப்பு நிகழ்வுகள் | Long Videos",
 "tags": ["Cauvery river Tamil", "Cauvery water dispute", "காவிரி நதி", "காவிரி நீர் பிரச்சினை", "Mettur dam", "Kallanai", "Cauvery tributaries", "Cauvery Water Management Authority", "Cauvery verdict 2018", "Hogenakkal falls", "TNPSC geography", "TNPSC Tamil Nadu rivers", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Tamil", "TNPSC Bites"],
 "desc": """காவிரி நதி எங்கே பிறக்கிறது? எந்த மாநிலங்கள் வழியாகப் பாய்கிறது? மேட்டூர் அணை, கல்லணை, டெல்டா, காவிரி நடுவர் மன்றம் (1990), 2007 தீர்ப்பு, உச்ச நீதிமன்றம் 16 பிப்ரவரி 2018, காவிரி நீர் மேலாண்மை ஆணையம். TNPSC புவியியல் பாடத்துக்கான எளிய தமிழ் விளக்கம்.

இந்த வீடியோவில்:
• தலைக்காவிரி, பிரம்மகிரி மலை, குடகு
• துணை ஆறுகள்: ஹேமாவதி, கபினி, பவானி, அமராவதி, நொய்யல்
• ஒகேனக்கல், ஸ்ரீரங்கம் தீவு
• மேட்டூர் அணை (1934), கல்லணை
• டெல்டா மாவட்டங்கள்
• 2007 தீர்ப்பு: 726 டிஎம்சி பங்கீடு
• 2018 உச்ச நீதிமன்ற தீர்ப்பு, காவிரி நீர் மேலாண்மை ஆணையம்

TNPSC Group 1, 2, 4 தேர்வுக்கு பயனுள்ளது. தினமும் மாலை 6 மணிக்கு ஒரு புதிய TNPSC வீடியோ. SUBSCRIBE செய்யுங்கள்.

இந்த வீடியோவின் படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை.

#TNPSC #Cauvery #TNPSCGeography #TNPSCBites"""}
json.dump({"title": META["title"], "meta": META, "shots": out, "scenes": scenes, "anims": {}, "thumb": [1, 3, 5], "shorts": [],
           "thumb_gen": {"titles": [], "picks": [], "sources": [], "queries": ["Kaveri", "Mettur Dam", "Kallanai"],
                         "prompt": "Create a YouTube thumbnail, 16:9, high click-through, cinematic. Aerial view of a wide river splitting a green delta, with a dam spilling water and a courtroom gavel icon, real photo of Mettur Dam as hero. Big bold outlined yellow Tamil headline exactly: காவிரி யாருக்கு சொந்தம்? Modern bold Tamil font, thick dark outline, glow."},
           "exam_cards": ["பிறப்பிடம்: தலைக்காவிரி (பிரம்மகிரி, குடகு); நீளம் சுமார் 800 கி.மீ.",
                          "துணை ஆறுகள்: ஹேமாவதி, கபினி, பவானி, அமராவதி, நொய்யல்.",
                          "மேட்டூர் அணை: 1925-1934 (ஸ்டான்லி நீர்த்தேக்கம்); கல்லணை: கரிகாலன்.",
                          "நடுவர் மன்றம் 1990; இறுதித் தீர்ப்பு 2007: TN 419, கர்நாடகா 270, கேரளா 30, புதுச்சேரி 7 (726 TMC).",
                          "உச்ச நீதிமன்றம் 16 பிப்ரவரி 2018: TN 404.25, கர்நாடகா 284.75 TMC; ஆணையம் ஜூன் 2018."]},
          open("tools/story/d010.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(S), "shots", tot, "chars")
