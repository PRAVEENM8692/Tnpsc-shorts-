# Builds tools/story/d016.json: daily Long video 16 - Geography: Western Ghats (UNESCO 2012, 39 sites, 1,600 km, Palghat Gap ~30 km, Anamudi 2,695 m, Doddabetta 2,637 m; web-checked 31-12-2026).
import json
S = [
("கேரளாவுல ஜூன் மாசம் கொட்டோ கொட்டுன்னு மழை பெய்யுது. ஆனா மலைக்கு அந்தப் பக்கம் தமிழ்நாட்டுல அதே நாள்ல வெயில். ஒரே மேகம், ஒரே காத்து, ஆனா ரெண்டு பக்கமும் வேற வேற வானிலை. இதுக்குக் காரணம் நடுவுல நிக்கிற ஒரு பெரிய மலைச் சுவர். அதுதான் மேற்குத் தொடர்ச்சி மலை.",
 "Heavy monsoon rain and dark clouds on a green hill slope on one side, dry sunny farmland on the other side of the same mountain wall, wide cinematic view, realistic, no readable text.", "ஒரே மலை, ரெண்டு வானிலை"),
("மேற்குத் தொடர்ச்சி மலை இந்தியாவோட மேற்குக் கடற்கரைக்கு ஒட்டி, கடல்ல இருந்து 30 முதல் 50 கிலோமீட்டர் உள்ள, வடக்கு தெற்கா ஓடுது. நீளம் சுமார் 1,600 கிலோமீட்டர். குஜராத், மகாராஷ்டிரா, கோவா, கர்நாடகா, கேரளா வழியா வந்து தமிழ்நாட்டுல கன்னியாகுமரி பக்கம் முடியுது. வடக்குல இதை சஹ்யாத்ரின்னும் சொல்வாங்க.",
 "A map of India's west coast with a long green mountain chain running parallel to the sea from north to south, flat infographic style, no readable text.", "1,600 கி.மீ நீளம்"),
("இவ்வளவு நீளமான மலைத் தொடர்ல ஒரே ஒரு பெரிய இடைவெளிதான் இருக்கு. அது பாலக்காட்டு கணவாய், சுமார் 30 கிலோமீட்டர் அகலம். கேரளாவையும் தமிழ்நாட்டையும், அதாவது பாலக்காட்டையும் கோயம்புத்தூரையும் இணைக்கிற வழி இதுதான். இதுக்கு வடக்குல நீலகிரி, தெற்குல ஆனைமலை.",
 "An aerial view of a wide valley gap between two mountain ranges with a highway and a railway line passing through, realistic, no readable text.", "பாலக்காட்டு கணவாய்"),
("தமிழ்நாட்டுக்குள்ள மேற்குத் தொடர்ச்சி மலையில முக்கியமான பகுதிகள் நீலகிரி மலை, ஆனைமலை, பழனி மலை, அகத்தியர் மலை. ஊட்டி நீலகிரியில, வால்பாறை ஆனைமலையில, கொடைக்கானல் பழனி மலையில இருக்கு. இங்கதான் நம்ம மாநிலத்தோட பெரும்பாலான மலை வாசஸ்தலங்கள் இருக்கு.",
 "Four hill stations in a collage: tea gardens, a lake among pine trees, misty forest hills and a winding mountain road, realistic, no readable text.", "நம்ம மலைகள்"),
("மேற்குத் தொடர்ச்சி மலையோட உயரமான சிகரம் ஆனைமுடி, 2,695 மீட்டர். அது கேரளாவுல இருக்கு. இமயமலைக்குத் தெற்கே இந்தியாவுல இதுதான் உயரமான சிகரம். தமிழ்நாட்டோட உயரமான சிகரம் நீலகிரியில இருக்கிற தொட்டபெட்டா, 2,637 மீட்டர்.",
 "Two mountain peaks side by side with a measuring scale showing the heights, dramatic sunrise, flat infographic with realistic background, no readable text.", "ஆனைமுடி, தொட்டபெட்டா"),
("இப்போ மழை எப்படி மாறுதுன்னு பாருங்க. தென்மேற்குப் பருவக்காத்து கடல்ல இருந்து ஈரப்பதத்தோட வந்து இந்த மலையில மோதி மேல ஏறி குளிர்ந்து மேற்குச் சரிவுல கனமழையா பெய்யுது. மலையைத் தாண்டி கிழக்குப் பக்கம் வரும்போது காத்துல ஈரம் இருக்காது. அதுதான் மழை மறைவுப் பகுதி. அதனால தமிழ்நாட்டுக்கு முக்கிய மழை வடகிழக்குப் பருவக்காத்துல, அக்டோபர் முதல் டிசம்பர் வரை வருது.",
 "A cross-section diagram of wind carrying moisture rising over a mountain, heavy rain on one slope and dry land on the other slope, educational illustration, no readable text.", "மழை மறைவுப் பகுதி"),
("இந்த மலை ஆறுகளுக்கும் தாய். தாமிரபரணி அகத்தியர் மலையில பிறந்து திருநெல்வேலி வழியா கடல்ல கலக்குது. வைகை மேற்குத் தொடர்ச்சி மலையில பிறந்து மதுரை வழியா ஓடுது. தென் தமிழ்நாட்டுக் குடிநீருக்கும் விவசாயத்துக்கும் இந்த மலை தண்ணீர் தொட்டி மாதிரி.",
 "Mountain streams joining into a river that flows down through green farmland and a town, golden hour light, realistic, no readable text.", "ஆறுகளின் பிறப்பிடம்"),
("உயிரினங்களைப் பார்த்தா இந்த மலை ஒரு பொக்கிஷம். உலகத்துல உயிரினப் பன்மை அதிகமா இருக்கிற முக்கிய இடங்கள்ல இது ஒண்ணு. இங்க மட்டுமே இருக்கிற தாவரங்கள், விலங்குகள் ஏராளம். தமிழ்நாட்டோட மாநில விலங்கான வரையாடு நீலகிரி, ஆனைமலை மலைகள்ல வாழுது.",
 "A Nilgiri tahr standing on a steep grassy rocky cliff with misty green hills behind, realistic wildlife photograph style, no readable text.", "வரையாடு, மாநில விலங்கு"),
("2012ல யுனெஸ்கோ மேற்குத் தொடர்ச்சி மலையை உலகப் பாரம்பரிய இடமா அறிவிச்சது. மொத்தம் 39 தனித்தனி இடங்கள், 7 தொகுப்புகள். கேரளா, கர்நாடகா, தமிழ்நாடு, மகாராஷ்டிரா மாநிலங்கள்ல இருக்கு. தமிழ்நாட்டுல 6 இடங்கள். களக்காடு முண்டந்துறை புலிகள் காப்பகம், கரியன் சோலை, புல்மலை, முகுர்த்தி தேசியப் பூங்கா இதுல அடங்கும்.",
 "A UNESCO-style heritage emblem concept over a beautiful misty rainforest valley with a tiger reserve forest road, realistic, no readable text.", "உலகப் பாரம்பரிய இடம்"),
("இதோட பாதுகாப்பும் முக்கியம். நீலகிரி உயிர்க்கோளக் காப்பகம், அகத்தியர்மலை உயிர்க்கோளக் காப்பகம்னு ரெண்டு உயிர்க்கோளக் காப்பகங்கள் இந்த மலையில இருக்கு. அகத்தியர்மலைக்கு 2016ல யுனெஸ்கோ அங்கீகாரம் கிடைச்சது. களக்காடு முண்டந்துறை புலிகள் காப்பகம் அகத்தியர்மலை காப்பகத்துக்குள்ளதான் வருது.",
 "A dense evergreen forest canopy with a forest officer and a research team walking along a trail, realistic, faces soft, no readable text.", "உயிர்க்கோளக் காப்பகங்கள்"),
("ஆனா இந்த மலைக்கு அச்சுறுத்தலும் இருக்கு. காடு அழிப்பு, சுரங்கம், கட்டுமானம், நிலச்சரிவுகள். இதைப் பாதுகாக்க மாதவ் காட்கில் குழு, கஸ்தூரிரங்கன் குழுன்னு ரெண்டு நிபுணர் குழுக்கள் அறிக்கை கொடுத்தாங்க. சுற்றுச்சூழல் உணர்திறன் பகுதிகளை எப்படி வரையறுக்கிறதுங்கிறதுல மாநிலங்கள் இடையே கருத்து வேறுபாடும் இருக்கு.",
 "A hill slope with a landslide scar and construction machines next to a green forest, with a government committee report on a table in the foreground, realistic, no readable text.", "காப்பாற்றும் குழுக்கள்"),
("தேர்வுக்கு நினைவுல வச்சுக்கோங்க. நீளம் 1,600 கிலோமீட்டர். பாலக்காட்டு கணவாய் 30 கிலோமீட்டர். உயரமான சிகரம் ஆனைமுடி 2,695 மீட்டர். தமிழ்நாட்டோட உயரமான சிகரம் தொட்டபெட்டா 2,637 மீட்டர். யுனெஸ்கோ அங்கீகாரம் 2012, 39 இடங்கள். மலைக்கு மேற்கே கனமழை, கிழக்கே மழை மறைவு.",
 "A chalkboard with a simple sketch of a mountain range with numbers, soft warm light, calm, no readable text.", "தேர்வுக்கு நினைவில்"),
]
tot=sum(len(s[0]) for s in S)
out=[{"n":i,"nar":nar,"scene":scene,"text":text} for i,(nar,scene,text) in enumerate(S,1)]
scenes=[(1,"curious, the hook"),(2,"clear, the length"),(3,"clear, the gap"),(4,"warm, our hills"),(5,"proud, the peaks"),(6,"clear, the rain"),(7,"steady, the rivers"),(8,"warm, the wildlife"),(9,"proud, UNESCO"),(10,"steady, the reserves"),(11,"serious, the threats"),(12,"warm, for the exam")]
TITLE = "Western Ghats Tamil 🏔️ மேற்குத் தொடர்ச்சி மலை | TNPSC Geography"
META = {
 "title": TITLE,
 "thumb_big": "தமிழ்நாட்டு மழையைத் தடுக்கும் மலையா?", "thumb_sub": "மேற்குத் தொடர்ச்சி மலை | TNPSC",
 "playlist": "TNPSC நடப்பு நிகழ்வுகள் | Long Videos",
 "tags": ["Western Ghats Tamil", "மேற்குத் தொடர்ச்சி மலை", "Western Ghats UNESCO", "Western Ghats TNPSC", "Palghat Gap", "Anamudi", "Doddabetta", "Tamil Nadu geography", "TNPSC geography", "Indian geography Tamil", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Tamil", "TNPSC Bites"],
 "desc": """மேற்குத் தொடர்ச்சி மலை: 1,600 கி.மீ நீளம், பாலக்காட்டு கணவாய், ஆனைமுடி 2,695 மீ, தொட்டபெட்டா 2,637 மீ, யுனெஸ்கோ 2012 (39 இடங்கள்), மழை மறைவுப் பகுதி, ஆறுகள், உயிரினங்கள். TNPSC புவியியல் பகுதிக்கான எளிய விளக்கம்.

இந்த வீடியோவில்:
• மேற்குத் தொடர்ச்சி மலை எங்கே, எவ்வளவு நீளம்
• பாலக்காட்டு கணவாய்
• ஆனைமுடி, தொட்டபெட்டா சிகரங்கள்
• மழை எப்படி மாறுது (மழை மறைவுப் பகுதி)
• தாமிரபரணி, வைகை, வரையாடு
• யுனெஸ்கோ பாரம்பரிய இடங்கள், உயிர்க்கோளக் காப்பகங்கள்

TNPSC Group 1, 2, 4 தேர்வுக்கு பயனுள்ளது. தினமும் மாலை 6 மணிக்கு ஒரு புதிய TNPSC வீடியோ. SUBSCRIBE செய்யுங்கள்.

இந்த வீடியோவின் படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை.

#TNPSC #WesternGhats #Geography #TNPSCBites"""}
json.dump({"title": META["title"], "meta": META, "shots": out, "scenes": scenes, "anims": {}, "thumb": [1, 5, 8], "shorts": [],
           "thumb_gen": {"titles": [], "picks": [], "sources": [], "queries": ["Western Ghats", "Doddabetta Nilgiris", "Nilgiri tahr"],
                         "prompt": "Create a YouTube thumbnail, 16:9, high click-through, cinematic. A real photo of a misty Western Ghats mountain wall as hero, heavy rain clouds on one side and dry land on the other, bold outlined yellow Tamil headline exactly: தமிழ்நாட்டு மழையைத் தடுக்கும் மலையா? Modern bold Tamil font, thick dark outline."},
           "exam_cards": ["மேற்குத் தொடர்ச்சி மலை: நீளம் சுமார் 1,600 கி.மீ; பாலக்காட்டு கணவாய் சுமார் 30 கி.மீ.", "உயரமான சிகரம்: ஆனைமுடி 2,695 மீ (கேரளா); தமிழ்நாடு: தொட்டபெட்டா 2,637 மீ.", "யுனெஸ்கோ உலகப் பாரம்பரிய இடம்: 2012; 39 இடங்கள், 7 தொகுப்புகள்; தமிழ்நாட்டில் 6.", "தென்மேற்குப் பருவக்காற்று: மேற்குச் சரிவில் கனமழை; கிழக்கே மழை மறைவு; தமிழ்நாட்டுக்கு வடகிழக்குப் பருவமழை.", "தாமிரபரணி: அகத்தியர் மலை; வைகை: மேற்குத் தொடர்ச்சி மலை; மாநில விலங்கு வரையாடு."]},
          open("tools/story/d016.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(S), "shots", tot, "chars")
