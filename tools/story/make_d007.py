# Builds tools/story/d007.json: daily Long video 7 - Tamil Nadu administration: the District Collector and how a district is run.
# Facts: Collector post created in 1772 under Warren Hastings (Bengal) to collect land revenue; ICS -> IAS after independence, All India Services under Article 312, recruited by UPSC.
# Ryotwari system: Alexander Read and Thomas Munro, Baramahal (Salem region), 1790s; Munro Governor of Madras 1820-1827.
# Collector = District Magistrate + District Election Officer + chair of the District Disaster Management Authority (Disaster Management Act 2005).
# Revenue chain in Tamil Nadu: Collector > DRO > RDO / Sub-Collector (revenue division) > Tahsildar (taluk) > Revenue Inspector (firka) > VAO (village).
# Hereditary village offices (munsif, karnam) abolished in Tamil Nadu in 1980; VAO post created. Monday public grievance day at the Collectorate.
# 2019: five new districts (Kallakurichi, Tenkasi, Chengalpattu, Tirupathur, Ranipet); 2020: Mayiladuthurai, the 38th district.
# State level: Chief Secretary heads the administration; Secretariat at Fort St. George, Chennai.
import json
G = [
("curious and gripping, the hook",
 [("ஒரு மாவட்டத்துல பெரிய வெள்ளம் வருதுன்னு வெச்சுக்கோங்க. பள்ளிக்கூடத்துக்கு லீவு விடணுமா, மக்களை எங்க தங்க வைக்கணும், படகு எங்க இருந்து வரணும், இதையெல்லாம் யார் முடிவு பண்றாங்க? முதலமைச்சரா? இல்லை. அந்த மாவட்டத்தோட கலெக்டர்தான். ஒரு மாவட்டத்துல நடக்கிற கிட்டத்தட்ட எல்லா அரசு வேலைக்கும் மையப்புள்ளி கலெக்டர். அந்தப் பதவி எப்படி வந்தது, அவர் என்னென்ன வேலை பார்க்கிறார்னு இன்னைக்குப் பார்க்கலாம்.",
   "A flooded Tamil Nadu town street at dusk with rescue boats and a government officer in a white shirt directing workers under heavy rain, urgent mood, faces soft, no readable text, cinematic.", "மாவட்டத்தின் முடிவு யார் கையில்?", "")]),
("clear and explaining, where the post began",
 [("கலெக்டர்ங்கிற வார்த்தைக்கு அர்த்தமே வசூல் பண்றவர். 1772ல வாரன் ஹேஸ்டிங்ஸ் காலத்துல, கிழக்கிந்திய கம்பெனி நில வரியை வசூல் பண்ண இந்தப் பதவியை உருவாக்குச்சு. அப்போ கலெக்டரோட முக்கிய வேலை ஒண்ணுதான். கம்பெனிக்கு வரி வசூல் பண்ணிக் கொடுக்கணும். மக்கள் நலம் அப்போ அவங்க கவலை இல்லை.",
   "An old colonial era revenue office with a British officer at a wooden desk, ledgers and Indian farmers waiting outside, 18th century painting style, faces soft, no readable text.", "1772: கலெக்டர் பதவி பிறந்தது", ""),
  ("தமிழ்நாட்டுக்கும் இந்தக் கதையில ஒரு முக்கிய இடம் இருக்கு. 1790களில, இன்னைக்கு சேலம் பகுதியான பாரமஹாலில, அலெக்சாண்டர் ரீடும் தாமஸ் மன்றோவும் ரயத்துவாரி முறையைக் கொண்டு வந்தாங்க. இதுல இடைத்தரகர் இல்லாம, விவசாயிகிட்ட இருந்து நேரடியா அரசு வரி வசூல் பண்ணும். பின்னாடி 1820ல மன்றோ மதராஸ் கவர்னரா ஆனாரு. இந்த ரயத்துவாரி முறை, டி.என்.பி.எஸ்.சி தேர்வுல அடிக்கடி வர்ற கேள்வி.",
   "Rolling dry hills of Salem region with a small village, farmers in a field and two colonial officers on horseback at a distance, vintage painting style, no readable text.", "ரயத்துவாரி: ரீடு & மன்றோ", "")]),
("steady, from ICS to IAS",
 [("சுதந்திரத்துக்கு அப்புறம் இந்தக் கலெக்டர் பதவியோட நோக்கமே மாறிடுச்சு. முன்னாடி இருந்த ஐ.சி.எஸ், இந்திய ஆட்சிப் பணியா, அதாவது ஐ.ஏ.எஸ்ஸா மாறிச்சு. அரசியலமைப்போட 312வது பிரிவு, அகில இந்தியப் பணிகள் பத்திப் பேசுது. ஐ.ஏ.எஸ் அதிகாரிகளை யு.பி.எஸ்.சி தேர்வு வழியா தேர்ந்தெடுக்கிறாங்க. இன்னைக்கு கலெக்டரோட முதல் வேலை வரி வசூல் இல்லை, மக்களுக்கு அரசுத் திட்டங்களைக் கொண்டு சேர்க்கிறதுதான்.",
   "Young Indian civil service officers in formal clothes taking an oath in a grand hall with tall pillars, proud hopeful mood, faces soft, no readable text, cinematic.", "ICS → IAS | பிரிவு 312", "")]),
("energetic, the many hats of a Collector",
 [("ஒரு கலெக்டர் ஒரே நேரத்துல பல பதவிகள்ல இருக்கார். முதல்ல, வருவாய்த் துறையோட தலைவர். பட்டா, சிட்டா, நில அளவை, நில உரிமை சம்பந்தப்பட்ட எல்லா வேலைக்கும் அவர்தான் மேல. ரெண்டாவது, அவர் மாவட்ட ஆட்சித்துறை நடுவர், அதாவது டிஸ்ட்ரிக்ட் மேஜிஸ்ட்ரேட். சட்டம் ஒழுங்கு பிரச்சனை வந்தா, தடை உத்தரவு போடுற அதிகாரம் அவருக்கு இருக்கு.",
   "A busy Indian district collectorate office with stacks of land record files, a survey map on the wall and an officer signing papers, realistic, faces soft, no readable text.", "வருவாய் + மாவட்ட நடுவர்", ""),
  ("மூணாவது, தேர்தல் நேரத்துல அவர்தான் மாவட்டத் தேர்தல் அலுவலர். வாக்காளர் பட்டியல்ல இருந்து ஓட்டு எண்ணிக்கை வரைக்கும் அவரோட பொறுப்பு. நாலாவது, வெள்ளம், புயல் மாதிரி பேரிடர் வந்தா, 2005 பேரிடர் மேலாண்மைச் சட்டப்படி மாவட்டப் பேரிடர் மேலாண்மை ஆணையத்தோட தலைவரும் அவர்தான். அதனாலதான் மழைக்கு லீவு அறிவிப்பு கலெக்டர் பேர்ல வருது.",
   "Election officials sealing electronic voting machines in a hall, and a separate inset feeling of a cyclone over a coastal town, split cinematic mood, faces soft, no readable text.", "தேர்தல் அலுவலர் + பேரிடர் தலைவர்", "")]),
("clear, the chain below the Collector",
 [("ஒரு கலெக்டர் தனியா எல்லா கிராமத்தையும் பார்க்க முடியாது. அதுக்கு ஒரு படிக்கட்டு அமைப்பு இருக்கு. கலெக்டருக்குக் கீழ மாவட்ட வருவாய் அலுவலர், டி.ஆர்.ஓ. அடுத்து வருவாய்க் கோட்டத்துக்கு ஆர்.டி.ஓ அல்லது சப் கலெக்டர். அதுக்குக் கீழ தாலுகாவுக்குத் தாசில்தார். அப்புறம் குறுவட்டத்துக்கு வருவாய் ஆய்வாளர். கடைசியா ஒவ்வொரு கிராமத்துக்கும் கிராம நிர்வாக அலுவலர், வி.ஏ.ஓ.",
   "A clean flat infographic style illustration of a staircase of government office buildings from a big district office down to a small village office, educational, no readable text.", "கலெக்டர் → DRO → RDO → தாசில்தார் → RI → VAO", ""),
  ("இந்த வி.ஏ.ஓ பதவிக்குப் பின்னாடி ஒரு சுவாரஸ்யமான வரலாறு இருக்கு. முன்னாடி கிராமத்துல முன்சீப், கர்ணம் மாதிரி பதவிகள் பரம்பரை பரம்பரையா ஒரே குடும்பத்துக்குப் போகும். 1980ல தமிழ்நாடு அரசு அந்தப் பரம்பரைப் பதவிகளை ஒழிச்சுட்டு, தேர்வு மூலம் நியமிக்கப்படுற கிராம நிர்வாக அலுவலர் பதவியைக் கொண்டு வந்துச்சு. இன்னைக்கு டி.என்.பி.எஸ்.சி குரூப் நாலு தேர்வு மூலமா வி.ஏ.ஓ நியமனம் நடக்குது.",
   "A small rural Tamil Nadu village office with a tiled roof, villagers waiting with papers under a neem tree, warm afternoon light, faces soft, no readable text.", "1980: பரம்பரைப் பதவிகள் ஒழிப்பு, VAO வருகை", "")]),
("warm, the Collector and the common man",
 [("சாதாரண மனிதனுக்கும் கலெக்டருக்கும் நேரடி இணைப்பு ஒண்ணு இருக்கு. தமிழ்நாட்டுல ஒவ்வொரு திங்கள்கிழமையும் கலெக்டர் அலுவலகத்துல மக்கள் குறைதீர்க்கும் நாள் நடக்குது. பட்டா பிரச்சனை, பென்ஷன், சாலை, தண்ணீர், எதுவானாலும் மனு கொடுக்கலாம். அதோட அரசோட நலத்திட்டங்கள், மாவட்ட அளவுல சரியா மக்களுக்குப் போய்ச் சேருதான்னு கண்காணிக்கிறதும் கலெக்டர்தான்.",
   "A long queue of ordinary Tamil people holding petitions outside a district collectorate building on a sunny morning, hopeful mood, faces soft, no readable text, realistic.", "திங்கள்: மக்கள் குறைதீர்க்கும் நாள்", "")]),
("amazed, how many districts and why new ones",
 [("தமிழ்நாட்டுல இப்போ 38 மாவட்டங்கள் இருக்கு. 2019ல ஒரே வருஷத்துல அஞ்சு புது மாவட்டங்கள் வந்தது. கள்ளக்குறிச்சி, தென்காசி, செங்கல்பட்டு, திருப்பத்தூர், ராணிப்பேட்டை. 2020ல மயிலாடுதுறை 38வது மாவட்டமா உருவானது. ஏன் மாவட்டத்தைப் பிரிக்கிறாங்க? மாவட்டம் பெருசா இருந்தா, ஒரு கிராமத்து மனுஷன் கலெக்டர் அலுவலகத்துக்குப் போக நூறு கிலோமீட்டர் கூடப் பயணம் பண்ணணும். சின்ன மாவட்டம்னா நிர்வாகம் மக்களுக்குப் பக்கத்துல வரும்.",
   "A colourful stylised map of Tamil Nadu divided into many districts with a few newly highlighted glowing regions in the north and south, clean educational style, no readable text.", "தமிழ்நாடு: 38 மாவட்டங்கள்", "")]),
("serious, the state above the district",
 [("மாவட்டத்துக்கு மேல மாநில அளவுல யார் இருக்காங்க? அமைச்சர்கள் கொள்கை முடிவு எடுக்கிறாங்க. அதை நடைமுறைப்படுத்துற நிர்வாகத்தோட தலைவர் தலைமைச் செயலாளர். சென்னை செயின்ட் ஜார்ஜ் கோட்டையில இருக்கிற தலைமைச் செயலகத்துல இருந்து உத்தரவுகள் துறைச் செயலாளர்கள் வழியா மாவட்டத்துக்கு வரும். அங்க கலெக்டர் அதை மக்கள் வரைக்கும் கொண்டு சேர்க்கிறார். அதனால்தான் கலெக்டரை அரசோட கண்ணும் காதும்னு சொல்வாங்க.",
   "Fort St. George in Chennai with its white secretariat building and flagpole under a bright blue sky, grand and calm, no people in focus, no readable text, cinematic.", "செயின்ட் ஜார்ஜ் கோட்டை → மாவட்டம்", "")]),
("calm, the close with exam points",
 [("தேர்வுக்கு நினைவு வெச்சுக்கோங்க. கலெக்டர் பதவி 1772, வாரன் ஹேஸ்டிங்ஸ் காலம். ரயத்துவாரி முறை, அலெக்சாண்டர் ரீடு, தாமஸ் மன்றோ, பாரமஹால். அகில இந்தியப் பணிகள், பிரிவு 312. கலெக்டர், மாவட்ட நடுவர், மாவட்டத் தேர்தல் அலுவலர், மாவட்டப் பேரிடர் மேலாண்மை ஆணையத் தலைவர். வருவாய் வரிசை, கலெக்டர், டி.ஆர்.ஓ, ஆர்.டி.ஓ, தாசில்தார், வருவாய் ஆய்வாளர், வி.ஏ.ஓ. பரம்பரை கிராமப் பதவிகள் ஒழிப்பு 1980. தமிழ்நாட்டின் 38வது மாவட்டம் மயிலாடுதுறை. இதை ஒரு தடவை சொல்லிப் பாருங்க.",
   "A teacher-style illustration: a clean chalkboard with a simple ladder diagram and a small government building icon, soft warm light, calm mood, no readable text.", "தேர்வுக்கு நினைவில் வைக்க", ""),
  ("நாளைக்கு இதே நேரம் இன்னொரு தலைப்போட வர்றேன். வீடியோ பிடிச்சிருந்தா லைக் பண்ணுங்க, சேனலை சப்ஸ்கிரைப் பண்ணுங்க.",
   "A warm friendly closing scene: a Tamil village at dusk with lights coming on in houses and a small office with its lamp lit, peaceful, no people in focus.", "நாளை சந்திப்போம்!", "")]),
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
 "title": "District Collector என்றால் யார்? 🏛️ ஒரு மாவட்டம் எப்படி இயங்குது? | TNPSC TN Administration 🇮🇳",
 "thumb_big": "முதலமைச்சர் இல்லை, இவர்தான் மாவட்ட ராஜா!", "thumb_sub": "கலெக்டர் கதை | TNPSC",
 "playlist": "TNPSC நிர்வாகக் கதைகள் | Long Videos",
 "tags": ["District Collector Tamil", "Collector powers Tamil", "கலெக்டர்", "மாவட்ட ஆட்சியர்", "Tamil Nadu administration TNPSC", "TN administration Tamil", "Ryotwari system", "ரயத்துவாரி", "Thomas Munro", "VAO", "Tahsildar", "RDO", "38 districts Tamil Nadu", "Mayiladuthurai 38th district", "Article 312", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Bites"],
 "desc": """District Collector என்றால் யார்? ஒரு மாவட்டம் எப்படி இயங்குகிறது? 1772ல் பிறந்த கலெக்டர் பதவி முதல் இன்றைய ஐ.ஏ.எஸ் கலெக்டர் வரை, ரயத்துவாரி முறை, வருவாய் நிர்வாக வரிசை (DRO, RDO, தாசில்தார், VAO), தமிழ்நாட்டின் 38 மாவட்டங்கள். TNPSC தமிழ்நாடு நிர்வாகப் பாடத்துக்கான எளிய தமிழ் விளக்கம்.

இந்த வீடியோவில்:
• கலெக்டர் பதவியின் தொடக்கம் (1772), ரயத்துவாரி முறை (ரீடு, மன்றோ)
• ICS → IAS, அரசியலமைப்புப் பிரிவு 312
• கலெக்டரின் பணிகள்: வருவாய், மாவட்ட நடுவர், தேர்தல், பேரிடர்
• கலெக்டர் → DRO → RDO → தாசில்தார் → RI → VAO, 1980 சீர்திருத்தம்
• திங்கள் மக்கள் குறைதீர்க்கும் நாள், 38 மாவட்டங்கள், தலைமைச் செயலகம்

TNPSC Group 1, 2, 4 தேர்வுக்கு பயனுள்ளது. தினமும் மாலை 6 மணிக்கு ஒரு புதிய TNPSC வீடியோ. SUBSCRIBE செய்யுங்கள்.

இந்த வீடியோவின் படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை.

#TNPSC #DistrictCollector #TamilNaduAdministration #TNPSCGroup4 #TNPSCBites"""}
json.dump({"title": META["title"], "meta": META, "shots": out, "scenes": scenes, "anims": {}, "thumb": [1, 6, 10], "shorts": [],
           "thumb_gen": {"titles": [], "picks": [], "sources": [], "queries": ["Collectorate", "Fort St. George, India", "Thomas Munro"],
                         "prompt": "Create a YouTube thumbnail, 16:9, high click-through, cinematic. A powerful Indian district collector figure seen from behind facing a crowd and a collectorate building, with a district map of Tamil Nadu glowing. Big bold outlined yellow Tamil headline exactly: முதலமைச்சர் இல்லை, இவர்தான் மாவட்ட ராஜா! and a small red tag: TNPSC நிர்வாகம்"},
           "exam_cards": ["கலெக்டர் பதவி: 1772, வாரன் ஹேஸ்டிங்ஸ் காலம் (நில வரி வசூல்).",
                          "ரயத்துவாரி முறை: அலெக்சாண்டர் ரீடு, தாமஸ் மன்றோ, பாரமஹால் (1790கள்); மன்றோ மதராஸ் கவர்னர் 1820.",
                          "அகில இந்தியப் பணிகள்: பிரிவு 312; கலெக்டர் = மாவட்ட நடுவர் + தேர்தல் அலுவலர் + பேரிடர் ஆணையத் தலைவர் (2005 சட்டம்).",
                          "வரிசை: கலெக்டர் → DRO → RDO/சப் கலெக்டர் → தாசில்தார் → வருவாய் ஆய்வாளர் → VAO; பரம்பரைப் பதவிகள் ஒழிப்பு 1980.",
                          "2019: 5 புது மாவட்டங்கள்; 2020: மயிலாடுதுறை 38வது மாவட்டம்."]},
          open("tools/story/d007.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(n, "shots", sum(len(s["nar"]) for s in out), "chars")
