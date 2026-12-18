# Builds tools/story/d003.json: daily Long video 3 - Economics (Indian economy): planning in India, Five Year Plans to NITI Aayog.
# Facts used: Visvesvaraya "Planned Economy for India" 1934; National Planning Committee 1938; Bombay Plan 1944; Planning Commission set up March 1950 (not constitutional, not statutory); First Plan 1951-56 (Harrod-Domar, agriculture);
# Second Plan 1956-61 (Mahalanobis, heavy industry, Bhilai/Rourkela/Durgapur); Third Plan 1961-66 hit by 1962 and 1965 wars and drought; plan holiday 1966-69; Fifth Plan cut short 1978; 1991 crisis, gold pledged; Eighth Plan 1992-97;
# Twelfth Plan 2012-17 last; NITI Aayog replaced the Planning Commission on 1 Jan 2015; National Development Council approved plans.
import json
G = [
("curious and gripping, the hook",
 [("1991 ஜூலை. இந்தியாவோட அரசு தன்னோட தங்கத்தை விமானத்துல ஏத்தி வெளிநாட்டு வங்கிகள்ல அடமானம் வெச்சது. ஏன்னா நாட்டுல இறக்குமதிக்குக் கொடுக்கக் கூட டாலர் இல்ல. இதுக்கு நாற்பது வருஷம் முன்னாடி இந்தியா ஒரு பெரிய திட்டத்தோட தொடங்கினாங்க, ஐந்தாண்டுத் திட்டங்கள். அந்தத் திட்டங்கள் என்ன செஞ்சுது, ஏன் மூடப்பட்டது, இன்னைக்கு அதோட இடத்துல என்ன இருக்கு? பார்க்கலாம்.",
   "A heavy locked vault with gold bars being loaded into a cargo aircraft at night under floodlights, tense mood, cinematic, no people faces.", "1991: தங்கத்தை அடமானம் வைத்த இந்தியா", ""),
  ("அரசு திட்டம் போட்டு நாட்டோட பொருளாதாரத்தையே நடத்துறதுக்குப் பேர்தான் திட்டமிடல். சுதந்திரத்துக்குப் பிறகு இந்தியா இதையே தன்னோட வழியா தேர்ந்தெடுத்தது.",
   "A large wall map of India with colorful pins and arrows over factories, farms and roads, a planning-room style illustration, warm light.", "திட்டமிடல் என்றால் என்ன?", "")]),
("clear and explaining, before 1947",
 [("இந்த எண்ணம் சுதந்திரத்துக்கு முன்னாடியே தொடங்கிடுச்சு. 1934ல பொறியாளர் விஸ்வேஸ்வரய்யா 'திட்டமிட்ட பொருளாதாரம்'ன்னு ஒரு புத்தகம் எழுதினார். 1938ல காங்கிரஸ் தேசியத் திட்டக் குழுவை அமைச்சது. அதோட தலைவர் ஜவஹர்லால் நேரு. 1944ல இந்தியத் தொழிலதிபர்கள் பம்பாய்த் திட்டம்ங்கிற ஒரு திட்டத்தை வெளியிட்டாங்க.",
   "A vintage 1930s style desk with a thick book, blueprints of dams and factories, a lamp and old Indian map, sepia tone, no readable text, cinematic.", "1934, 1938, 1944: திட்டமிடல் எண்ணம்", ""),
  ("1950 மார்ச்சுல திட்டக் குழு அமைக்கப்பட்டது. இது ஒரு முக்கியமான தேர்வு குறிப்பு. திட்டக் குழு அரசியலமைப்புல சொல்லப்பட்ட அமைப்பு இல்ல. சட்டத்தால உருவாக்கப்பட்ட அமைப்பும் இல்ல. அரசோட தீர்மானத்தால உருவாக்கப்பட்ட அமைப்பு. பிரதமர் அதோட தலைவர்.",
   "A grand old government building with arched windows in warm evening light, a flag on top, a calm administrative mood, no people, cinematic.", "திட்டக் குழு, மார்ச் 1950", "")]),
("calm and clear, the early plans",
 [("முதல் ஐந்தாண்டுத் திட்டம், 1951 முதல் 1956 வரை. அப்போ நாடு உணவுக்கே கஷ்டப்பட்டுச்சு. அதனால விவசாயத்துக்கும் பாசனத்துக்கும்தான் முதல் இடம். பெரிய அணைகள் கட்டுற முயற்சிகள் இங்கதான் வேகம் எடுத்தது.",
   "Workers and bullock carts building a huge irrigation canal and dam with green fields behind, bright morning, cinematic documentary style.", "முதல் திட்டம் 1951–56: விவசாயம்", ""),
  ("இரண்டாம் திட்டம், 1956 முதல் 1961. இது இந்தியாவோட பொருளாதாரப் பாதையையே மாத்தின திட்டம். பி.சி. மகலனோபிஸ் அப்படிங்கிற புள்ளியியல் அறிஞரோட மாதிரி இதுக்கு அடிப்படை. இதுல கனரக தொழிற்சாலைகளுக்கு முக்கியத்துவம் கொடுத்தாங்க. பிலாய், ரூர்கேலா, துர்காபூர்ல எஃகு ஆலைகள் இந்தக் காலத்துலதான் வந்தது.",
   "A huge steel plant at dusk with glowing furnaces, chimneys and molten steel sparks, heavy industry mood, cinematic.", "இரண்டாம் திட்டம்: கனரகத் தொழில்", ""),
  ("மூணாம் திட்டம், 1961 முதல் 1966. இது எதிர்பார்த்த அளவு வெற்றி பெறல. 1962ல சீனப் போர், 1965ல பாகிஸ்தான் போர், அதோட கடுமையான வறட்சி. அதனால 1966 முதல் 1969 வரை, மூணு வருஷம் தனித்தனி ஆண்டுத் திட்டங்கள் மட்டும் போட்டாங்க. இதை 'திட்ட விடுமுறை'ன்னு சொல்றாங்க.",
   "A dry cracked farmland under a harsh sun with a lone farmer and a worried mood, muted colors, cinematic.", "மூன்றாம் திட்டம்: போர், வறட்சி, திட்ட விடுமுறை", "")]),
("serious, the middle years",
 [("நான்காவது திட்டம் 1969ல தொடங்கினது. ஐந்தாவது திட்டம் 1974ல தொடங்கினாலும், 1978ல ஆட்சி மாறினப்போ ஒரு வருஷம் முன்னாடியே நிறுத்திட்டாங்க. அப்புறம் வந்த ஆறாவது திட்டம் 1980 முதல் 1985. இந்தக் காலத்துல வறுமையை ஒழிக்கறதுக்கு சிறப்புத் திட்டங்கள் தொடங்கினாங்க.",
   "An Indian village scene with a new rural road, a small school building and people queuing at a government camp, hazy sunlight, cinematic.", "4, 5, 6ஆம் திட்டங்கள்", ""),
  ("ஆனா 80கள் முடியும்போது, அரசு வாங்கின கடன் கூடிடுச்சு. வெளிநாட்டுப் பணம் தீர்ந்து போச்சு. 1991ல நாடு பெரிய நெருக்கடியில மாட்டிச்சு. அப்போதான் முதல்ல சொன்ன தங்க அடமானம் நடந்தது.",
   "A stock-market style big screen showing falling red arrows in a quiet trading hall, tense mood, no readable text, no people, cinematic.", "1991 நெருக்கடி", "")]),
("hopeful, the turn",
 [("இதுக்குப் பிறகு இந்தியா பாதையை மாத்திச்சு. தாராளமயமாக்கல், தனியார்மயமாக்கல், உலகமயமாக்கல். தொழிலுக்கு அரசு அனுமதி பெறுகிற முறையைத் தளர்த்தினாங்க. எட்டாவது திட்டம், 1992 முதல் 1997, இந்தப் புதிய பாதையில எழுதப்பட்ட முதல் திட்டம். இங்க அரசு எல்லாத்தையும் நடத்தாம, தனியார் துறைக்கு வழிகாட்டுற வேலையைச் செய்யுது. இதைக் 'குறிப்பிடும் திட்டமிடல்'ன்னு சொல்றாங்க.",
   "A modern Indian city skyline with busy roads, IT office towers and new highways at golden hour, optimistic mood, cinematic.", "எட்டாம் திட்டம் 1992–97: புதிய பாதை", "")]),
("clear, how a plan was made",
 [("ஒரு திட்டம் எப்படி உருவாகும்? திட்டக் குழு வரைவு தயாரிக்கும். அதைத் தேசிய வளர்ச்சிக் குழு ஒப்புதல் கொடுக்கும். அந்தக் குழுவுல பிரதமரும் எல்லா மாநில முதலமைச்சர்களும் இருப்பாங்க. அப்புறம்தான் நாடாளுமன்றத்துக்கு வரும்.",
   "A big round conference table with chairs, a map of India on the wall and files, empty room in soft light, no people, cinematic.", "வரைவு → தேசிய வளர்ச்சிக் குழு → நாடாளுமன்றம்", ""),
  ("2012 முதல் 2017 வரை நடந்தது பன்னிரண்டாவது திட்டம். அதுதான் கடைசி ஐந்தாண்டுத் திட்டம்.",
   "A calendar page flipping to the end with a sunset over a road, reflective mood, cinematic.", "கடைசி திட்டம்: 2012–17", "")]),
("amazed, NITI Aayog",
 [("2014 சுதந்திர தின உரையில பிரதமர் திட்டக் குழுவை மாத்தப் போறதா அறிவிச்சார். 2015 ஜனவரி 1ம் தேதி திட்டக் குழுவுக்குப் பதிலா நிதி ஆயோக் வந்தது. நிதி ஆயோக்னா, இந்தியாவை மாற்றுவதற்கான தேசிய நிறுவனம். இது ஒரு சிந்தனைக் குழு போல வேலை செய்யுது.",
   "A modern glass government office building with a flag at sunrise, fresh and hopeful mood, no people, cinematic.", "ஜனவரி 1, 2015: நிதி ஆயோக்", ""),
  ("திட்டக் குழு மேல இருந்து மாநிலங்களுக்குப் பணம் ஒதுக்கி ஆணையிடுற அமைப்பா இருந்தது. நிதி ஆயோக் மாநிலங்களோட சேர்ந்து யோசிக்கிற அமைப்பா இருக்கணும்ங்கிறது நோக்கம். அதனால இதோட ஆளுநர் குழுவுல எல்லா மாநில முதலமைச்சர்களும் இருக்காங்க. இன்னொரு முக்கிய மாற்றம், ஐந்தாண்டுத் திட்டங்கள் இனி இல்ல. அதுக்குப் பதிலா நீண்ட கால, குறுகிய கால செயல் திட்டங்கள் போடுறாங்க.",
   "Representatives of different Indian states sitting around a round table with colorful state flags in the background, cooperative mood, faces not detailed, cinematic.", "மேலிருந்து ஆணை → மாநிலங்களோடு கூட்டு", "")]),
("calm, the close with exam points",
 [("தேர்வுக்கு நினைவு வெச்சுக்கோங்க. திட்டக் குழு 1950 மார்ச், அரசின் தீர்மானத்தால உருவானது. முதல் திட்டம் 1951 முதல் 56, விவசாயம். இரண்டாம் திட்டம் 1956 முதல் 61, கனரகத் தொழில். மூணாம் திட்டத்துக்குப் பிறகு திட்ட விடுமுறை. 1991ல புதிய பொருளாதாரக் கொள்கை. கடைசித் திட்டம் 2012 முதல் 17. நிதி ஆயோக் 2015 ஜனவரி 1.",
   "A teacher-style illustration: a clean chalkboard with a simple timeline line from 1950 to 2015 and small dots, soft warm light, calm mood, no readable text.", "தேர்வுக்கு நினைவில் வைக்க", ""),
  ("நாளைக்கு இதே நேரம் இன்னொரு தலைப்போட வர்றேன். வீடியோ பிடிச்சிருந்தா லைக் பண்ணுங்க, சேனலை சப்ஸ்கிரைப் பண்ணுங்க.",
   "A warm friendly closing scene: an Indian village road leading toward a modern city skyline at golden hour, peaceful.", "நாளை சந்திப்போம்!", "")]),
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
 "title": "திட்டக் குழு ஏன் மூடப்பட்டது? ஐந்தாண்டுத் திட்டம் முதல் நிதி ஆயோக் வரை | TNPSC Economy",
 "thumb_big": "திட்டக் குழு ஏன் மூடப்பட்டது?", "thumb_sub": "ஐந்தாண்டுத் திட்டங்கள் | TNPSC Economy",
 "playlist": "TNPSC பொருளாதாரக் கதைகள் | Long Videos",
 "tags": ["TNPSC Economy", "indian economy tamil tnpsc", "tnpsc group 1 economy", "ஐந்தாண்டுத் திட்டங்கள்", "Five Year Plans in Tamil", "Planning Commission", "NITI Aayog in Tamil", "நிதி ஆயோக்", "திட்டக் குழு", "1991 economic reforms", "Mahalanobis model", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Bites"],
 "desc": """இந்தியாவின் திட்டமிடல் கதை: சுதந்திரத்துக்கு முந்தைய திட்ட எண்ணங்கள், 1950 திட்டக் குழு, ஐந்தாண்டுத் திட்டங்கள், 1991 நெருக்கடி, 2015 நிதி ஆயோக். TNPSC பொருளாதாரத் தேர்வுக்கான எளிய தமிழ் விளக்கம்.

இந்த வீடியோவில்:
• 1934 விஸ்வேஸ்வரய்யா, 1938 தேசியத் திட்டக் குழு, 1944 பம்பாய்த் திட்டம்
• திட்டக் குழு (மார்ச் 1950): அரசியலமைப்பு அல்லது சட்ட அமைப்பு அல்ல
• முதல், இரண்டாம், மூன்றாம் திட்டங்கள், திட்ட விடுமுறை
• 1991 நெருக்கடி, எட்டாம் திட்டம், கடைசித் திட்டம் 2012–17
• நிதி ஆயோக் (1 ஜனவரி 2015) மற்றும் திட்டக் குழுவுடன் வேறுபாடு

TNPSC Group 1, 2, 4 தேர்வுக்கு பயனுள்ளது. தினமும் மாலை 6 மணிக்கு ஒரு புதிய TNPSC வீடியோ. SUBSCRIBE செய்யுங்கள்.

இந்த வீடியோவின் படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை.

#TNPSC #TNPSCEconomy #NITIAayog #ஐந்தாண்டுத்திட்டம் #TNPSCBites"""}
json.dump({"title": META["title"], "meta": META, "shots": out, "scenes": scenes, "anims": {}, "thumb": [1, 7, 12], "shorts": [],
           "thumb_gen": {"titles": [], "picks": [], "sources": [], "queries": ["Bhilai steel plant", "Parliament House New Delhi", "India dam construction 1950s"],
                         "prompt": "Create a YouTube thumbnail, 16:9, high click-through, cinematic. Left: an old, dusty government building and old steel mill in warm sepia tone with a big red X mark. Right: a modern glass office tower in bright blue tone. A bold white zigzag crack splits the two halves. Big bold outlined yellow Tamil headline exactly: திட்டக் குழு ஏன் மூடப்பட்டது? and a small red tag: TNPSC பொருளாதாரம்"},
           "exam_cards": ["திட்டக் குழு: மார்ச் 1950, அரசின் தீர்மானத்தால் உருவானது (அரசியலமைப்பு/சட்ட அமைப்பு அல்ல); பிரதமர் தலைவர்.",
                          "முதல் திட்டம் 1951–56: விவசாயம், பாசனம். இரண்டாம் திட்டம் 1956–61: மகலனோபிஸ் மாதிரி, கனரகத் தொழில் (பிலாய், ரூர்கேலா, துர்காபூர்).",
                          "மூன்றாம் திட்டம் 1961–66 (1962, 1965 போர், வறட்சி); 1966–69 திட்ட விடுமுறை; ஐந்தாம் திட்டம் 1978ல் ஒரு ஆண்டு முன்பே நிறுத்தம்.",
                          "1991 நெருக்கடி; புதிய பொருளாதாரக் கொள்கை (தாராளமயம், தனியார்மயம், உலகமயம்); எட்டாம் திட்டம் 1992–97; கடைசி 12ஆம் திட்டம் 2012–17.",
                          "நிதி ஆயோக்: 1 ஜனவரி 2015, திட்டக் குழுவுக்குப் பதிலாக; ஆளுநர் குழுவில் முதலமைச்சர்கள்; ஐந்தாண்டுத் திட்டங்கள் நிறுத்தம்."]},
          open("tools/story/d003.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(n, "shots", sum(len(s["nar"]) for s in out), "chars")
