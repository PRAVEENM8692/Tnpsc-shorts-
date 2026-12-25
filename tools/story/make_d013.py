# Builds tools/story/d013.json: daily Long video 13 - TN Administration: Panchayat Raj in Tamil Nadu (73rd Amendment 24 Apr 1993, TN Panchayats Act 1994, gram sabha 6 times a year; web-checked 25-12-2026).
# Facts checked: GST 2.0 = 56th GST Council 3 Sep 2025, effective 22 Sep 2025, slabs 5% and 18% (12% and 28% removed) + 40% demerit rate (web-checked 25-12-2026).
import json
S = [
("உங்க ஊர்ல ரோடு போடணுமா, குடிதண்ணீர் வேணுமா, யார்கிட்ட கேப்பீங்க? முதல்ல ஊராட்சித் தலைவர்கிட்டதான். இந்த ஊராட்சி அமைப்பு இன்னைக்கு வந்தது இல்ல. ஆயிரம் வருஷத்துக்கு முன்னாடியே தமிழ்நாட்டுல கிராமங்கள் தங்களைத் தாங்களே ஆண்டுகிட்டாங்க. அந்தக் கதையையும் இன்றைய அமைப்பையும் ஒண்ணா பார்க்கலாம்.",
 "A Tamil village square with a banyan tree, villagers gathered and talking with a panchayat president, warm daylight, realistic, faces soft, no readable text.", "ஊர் ஆட்சி"),
("பழைய காலத்துல உத்திரமேரூர் கல்வெட்டு ரொம்ப புகழ் பெற்றது. காஞ்சிபுரம் பக்கத்துல இருக்கு. முதலாம் பராந்தக சோழன் காலத்துல, கி.பி. 920 வாக்குல, ஊர்ச் சபைக்கு உறுப்பினர்களைத் தேர்ந்தெடுக்கிற முறையை அந்தக் கல்வெட்டு விளக்குது. குடவோலை முறைன்னு பேரு. பனை ஓலையில பேரை எழுதி குடத்துல போட்டு, ஒரு சிறுவன் எடுத்துத் தேர்ந்தெடுப்பான்.",
 "An ancient Chola temple wall with stone inscriptions and a clay pot with palm leaves beside it, golden light, realistic, no readable text.", "குடவோலை முறை"),
("பல நூற்றாண்டு கழிச்சு, சுதந்திரத்துக்குப் பிறகு, 1957ல பல்வந்த் ராய் மேத்தா குழு மூன்றடுக்கு பஞ்சாயத்து முறையைப் பரிந்துரைச்சது. தமிழ்நாட்டுல 1958ல பஞ்சாயத்துச் சட்டம் வந்தது. அப்போ ஊராட்சிகளும் ஊராட்சி ஒன்றியங்களும் ரெண்டடுக்கா இருந்தன. மாவட்ட வாரியங்கள் ரத்து செய்யப்பட்டன.",
 "A vintage black-and-white style meeting of officials with a map of a district on the wall, realistic, faces soft, no readable text.", "1957, 1958"),
("பெரிய திருப்பம் 1992ல வந்தது. 73வது அரசியலமைப்புத் திருத்தம், 1993 ஏப்ரல் 24ம் தேதி நடைமுறைக்கு வந்தது. அதுக்கு அந்த நாளை தேசிய பஞ்சாயத்து ராஜ் நாளா கொண்டாடுறாங்க. இந்தத் திருத்தம் அரசியலமைப்புல பகுதி ஒன்பதைச் சேர்த்தது, அதாவது 243 முதல் 243ஓ வரையான பிரிவுகள். மூன்றடுக்கு முறை கட்டாயம். பதினோராவது அட்டவணையில 29 பாடங்கள் ஊராட்சிகளுக்கு ஒதுக்கப்பட்டன.",
 "A constitution book open beside a small Indian flag and a village map, soft light, realistic, no readable text.", "73வது திருத்தம்"),
("அந்த அரசியலமைப்புத் திருத்தத்தின் அடிப்படையில தமிழ்நாடு 1994ல தன்னோட பஞ்சாயத்துச் சட்டத்தைக் கொண்டு வந்தது. தமிழ்நாடு பஞ்சாயத்துச் சட்டம், 1994. இதுதான் இன்னைக்கு நம்ம ஊராட்சி அமைப்புக்கு அடிப்படை. மூணு அடுக்கு: கிராம ஊராட்சி, ஊராட்சி ஒன்றியம், மாவட்ட ஊராட்சி.",
 "A clear three-level pyramid of village, block and district buildings, flat illustration, no readable text.", "TN பஞ்சாயத்துச் சட்டம் 1994"),
("கீழ் அடுக்கு கிராம ஊராட்சி. தமிழ்நாட்டுல சுமார் பன்னிரண்டாயத்து ஐநூறுக்கும் மேல கிராம ஊராட்சிகள் இருக்கு. மக்கள் தொகைக்கு ஏத்த மாதிரி ஒவ்வொரு ஊராட்சிக்கும் ஆறு, ஒன்பது, பன்னிரண்டு, அல்லது பதினைஞ்சு வார்டு உறுப்பினர்கள். வார்டு உறுப்பினர்களையும் ஊராட்சித் தலைவரையும் மக்கள் நேரடியா கட்சி சின்னம் இல்லாம தேர்ந்தெடுக்கிறாங்க.",
 "A voting queue of villagers outside a village school with a ballot box, daylight, realistic, faces soft, no readable text.", "கிராம ஊராட்சி"),
("கிராம சபை ரொம்ப முக்கியம். ஊர்ல ஓட்டுப் போடுற எல்லாரும் சேர்ந்ததுதான் கிராம சபை. இதுல ஊர் வரவு செலவு, திட்டங்களோட பயனாளிகள் எல்லாம் பேசப்படும். முன்னாடி வருஷத்துக்கு நாலு தடவை: ஜனவரி 26, மே 1, ஆகஸ்ட் 15, அக்டோபர் 2. 2021ல புதுசா மார்ச் 22 உலக தண்ணீர் நாள், நவம்பர் 1 உள்ளாட்சி நாள் சேர்த்து, இப்போ வருஷத்துக்கு ஆறு தடவை.",
 "A large gram sabha meeting in a village open ground with people seated on the ground, realistic, faces soft, no readable text.", "கிராம சபை: 6 முறை"),
("நடுவுல ஊராட்சி ஒன்றியம். இது ஒரு வட்டார வளர்ச்சி ஒன்றியத்துக்கு சமம். தமிழ்நாட்டுல சுமார் 388 ஊராட்சி ஒன்றியங்கள் இருக்குன்னு சொல்றாங்க. சில ஆவணங்கள்ல 385ன்னும் வருது. இதோட தலைவரை மக்கள் நேரடியா தேர்ந்தெடுக்கிறதில்ல. ஒன்றியக் குழு உறுப்பினர்கள் சேர்ந்து மறைமுகமா தேர்ந்தெடுப்பாங்க. இங்கதான் வளர்ச்சித் திட்டங்கள் பெரும்பாலும் செயல்படுத்தப்படுது.",
 "A block development office building with staff and village visitors at the entrance, realistic, faces soft, no readable text.", "ஊராட்சி ஒன்றியம்"),
("மேல் அடுக்கு மாவட்ட ஊராட்சி. இதோட தலைவரும் மறைமுகமா தேர்ந்தெடுக்கப்படுறாரு. தமிழ்நாட்டுல மாவட்ட ஊராட்சிக்கு முக்கியமா ஆலோசனை, திட்டமிடல் பொறுப்புதான். திட்டங்களை நிறைவேற்றுறது பெரும்பாலும் ஊராட்சி ஒன்றியங்களும் கிராம ஊராட்சிகளும்தான். இது தேர்வுல கேட்கப்படுற நுணுக்கம்.",
 "A district headquarters building with a map of districts and a planning table, realistic, no readable text.", "மாவட்ட ஊராட்சி"),
("அரசியலமைப்பு தர்ற பாதுகாப்புகளும் இருக்கு. மாநிலத் தேர்தல் ஆணையம், பிரிவு 243கே. அது ஊராட்சித் தேர்தலை நடத்தும். மாநில நிதி ஆணையம், பிரிவு 243ஐ. ஐந்து வருஷத்துக்கு ஒரு தடவை அமைக்கப்படும். ஊராட்சிகளுக்குப் பணப் பகிர்வு பத்தி பரிந்துரை தரும். ஊராட்சிகளோட பதவிக்காலம் ஐந்து வருஷம். அந்தக் காலம் முடியுறதுக்கு முன்னாடியே தேர்தல் நடத்தணும்ங்கிறது அரசியலமைப்பு விதி. தேர்தல் தள்ளிப் போனா, நீதிமன்றங்கள் தலையிடுற வழக்குகளும் நடந்திருக்கு. அதனாலதான் ஒரு தனி சுதந்திர ஆணையம் தேவைப்படுது.",
 "A government office table with a ballot box, a finance ledger and two officials in discussion, realistic, faces soft, no readable text.", "தேர்தல், நிதி ஆணையம்"),
("பெண்களுக்கான இடஒதுக்கீடும் முக்கியம். அரசியலமைப்பு மூணுல ஒரு பங்கு இடங்களை பெண்களுக்கு ஒதுக்குது. தமிழ்நாடு அதை 50 சதவீதமா உயர்த்தியிருக்கு. இதனால பல கிராமங்கள்ல பெண்கள் ஊராட்சித் தலைவர்களா இருக்காங்க. இது பெண்கள் அரசியல்ல முன்னேற ஒரு பெரிய வாய்ப்பா பார்க்கப்படுது. அதே நேரம் சில இடங்கள்ல குடும்ப ஆண்கள் பின்னாடி இருந்து முடிவு எடுக்குறாங்கன்னு விமர்சனமும் இருக்கு. தாழ்த்தப்பட்டோர், பழங்குடியினருக்கும் மக்கள் தொகைக்கு ஏத்த இடஒதுக்கீடு உண்டு.",
 "A woman panchayat president addressing villagers with confidence, daylight, realistic, faces soft, no readable text.", "50% பெண்கள்"),
("நகரங்களுக்கும் இதே மாதிரி ஒரு அமைப்பு இருக்கு. 74வது அரசியலமைப்புத் திருத்தம் நகர்ப்புற உள்ளாட்சிகளுக்கானது. இது 1993 ஜூன் 1ம் தேதி நடைமுறைக்கு வந்தது. மாநகராட்சிகள், நகராட்சிகள், பேரூராட்சிகள்னு மூணு வகை. சென்னை மாநகராட்சி 1688ல தொடங்கினது. உலகத்துல இங்கிலாந்துக்கு வெளியே இருக்கற பழமையான மாநகராட்சின்னு சொல்வாங்க. கிராமம் ஒரு ஊராட்சி, நகரம் ஒரு நகராட்சி, இதுதான் அடிப்படை வித்தியாசம். ரெண்டுமே உள்ளாட்சி அமைப்புகள்தான்.",
 "A busy Chennai city civic office building with a municipal flag and citizens at the entrance, realistic, faces soft, no readable text.", "நகர்ப்புற உள்ளாட்சி"),
("தேர்வுக்கு நினைவுல வச்சுக்கோங்க. நகர்ப்புறத்துக்கு 74வது திருத்தம், 1993 ஜூன் 1. உத்திரமேரூர் கல்வெட்டு, முதலாம் பராந்தக சோழன், குடவோலை முறை. 73வது திருத்தம், 1993 ஏப்ரல் 24, பகுதி ஒன்பது, பதினோராவது அட்டவணை 29 பாடங்கள். தமிழ்நாடு பஞ்சாயத்துச் சட்டம் 1994. கிராம சபை வருஷத்துக்கு ஆறு. தேர்தல் ஆணையம் 243கே, நிதி ஆணையம் 243ஐ. வீடியோ பிடிச்சிருந்தா லைக் பண்ணுங்க, சேனலை சப்ஸ்கிரைப் பண்ணுங்க.",
 "A chalkboard with a three-level diagram and a village icon, soft warm light, calm, no readable text.", "தேர்வுக்கு நினைவில்"),
]
tot=sum(len(s[0]) for s in S)
out=[{"n":i,"nar":nar,"scene":scene,"text":text} for i,(nar,scene,text) in enumerate(S,1)]
scenes=[(1,"curious, the hook"),(2,"clear, indirect tax"),(3,"serious, the old mess"),(4,"clear, the amendment"),(5,"proud, the launch"),(6,"clear, four types"),(7,"serious, the Council"),(8,"clear, what is outside"),(9,"steady, old slabs"),(10,"energetic, GST 2.0"),(11,"steady, the debate"),(12,"warm, for ordinary people"),(13,"calm, exam points")]
META = {
 "title": "Panchayat Raj Tamil 🏛️ ஊராட்சி அமைப்பு: குடவோலை முதல் கிராம சபை வரை | TNPSC Polity",
 "thumb_big": "உங்க ஊர் முதலாளி யார்?", "thumb_sub": "ஊராட்சி கதை | TNPSC",
 "playlist": "TNPSC நடப்பு நிகழ்வுகள் | Long Videos",
 "tags": ["Panchayat Raj Tamil", "பஞ்சாயத்து ராஜ்", "ஊராட்சி", "கிராம சபை", "gram sabha Tamil", "73rd amendment", "Tamil Nadu Panchayats Act 1994", "Uthiramerur inscription", "குடவோலை", "local body elections Tamil Nadu", "TNPSC polity", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Tamil", "TNPSC Bites"],
 "desc": """ஊராட்சி அமைப்பு: உத்திரமேரூர் குடவோலை முறை, 73வது அரசியலமைப்புத் திருத்தம் (24 ஏப்ரல் 1993), தமிழ்நாடு பஞ்சாயத்துச் சட்டம் 1994, மூன்றடுக்கு அமைப்பு, கிராம சபை (வருடத்துக்கு 6 முறை), மாநிலத் தேர்தல் ஆணையம், மாநில நிதி ஆணையம், பெண்கள் இடஒதுக்கீடு. TNPSC தமிழ்நாடு நிர்வாகம் பகுதிக்கான எளிய விளக்கம்.

இந்த வீடியோவில்:
• உத்திரமேரூர் கல்வெட்டு
• 1957 பல்வந்த் ராய் மேத்தா குழு
• 73வது திருத்தம்
• மூன்றடுக்கு ஊராட்சி
• கிராம சபை
• தேர்தல் மற்றும் நிதி ஆணையம்
• 50% பெண்கள் இடஒதுக்கீடு

TNPSC Group 1, 2, 4 தேர்வுக்கு பயனுள்ளது. தினமும் மாலை 6 மணிக்கு ஒரு புதிய TNPSC வீடியோ. SUBSCRIBE செய்யுங்கள்.

இந்த வீடியோவின் படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை.

#TNPSC #PanchayatRaj #GramSabha #TNPSCBites"""}
json.dump({"title": META["title"], "meta": META, "shots": out, "scenes": scenes, "anims": {}, "thumb": [1, 2, 8], "shorts": [],
           "thumb_gen": {"titles": [], "picks": [], "sources": [], "queries": ["Uthiramerur", "Gram panchayat", "Panchayati raj"],
                         "prompt": "Create a YouTube thumbnail, 16:9, high click-through, cinematic. Real photo of a Tamil Nadu gram sabha meeting as hero, a woman panchayat president in front, bold outlined yellow Tamil headline exactly: உங்க ஊர் முதலாளி யார்? Modern bold Tamil font, thick dark outline."},
           "exam_cards": ["உத்திரமேரூர் கல்வெட்டு: முதலாம் பராந்தக சோழன், குடவோலை முறை.", "73வது திருத்தம்: நடைமுறை 24 ஏப்ரல் 1993; பகுதி IX; 11வது அட்டவணை 29 பாடங்கள்.", "TN பஞ்சாயத்துச் சட்டம் 1994: கிராம ஊராட்சி, ஊராட்சி ஒன்றியம், மாவட்ட ஊராட்சி.", "கிராம சபை: வருடத்துக்கு 6 முறை.", "மாநிலத் தேர்தல் ஆணையம் 243K; மாநில நிதி ஆணையம் 243I."]},
          open("tools/story/d013.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(S), "shots", tot, "chars")
