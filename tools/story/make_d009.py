# Builds tools/story/d009.json: daily Long video 9 - Socio-economic issues: school meals (Kamarajar -> MGR noon meal -> PM POSHAN -> TN breakfast scheme).
# Facts: Kamarajar CM 1954-63, midday meal in Madras state schools from 1956; MGR Nutritious Noon Meal Scheme 1982; national scheme (NP-NSPE) 15 Aug 1995;
# Supreme Court PUCL v Union of India (Right to Food) order 28 Nov 2001: cooked midday meal in govt primary schools; Art 21A via 86th Amendment 2002; RTE Act 2009 in force 1 Apr 2010;
# National Food Security Act 2013 (up to 75% rural / 50% urban; 5 kg per person per month at Rs 3/2/1; Antyodaya 35 kg); PM POSHAN renamed 2021 (Balvatika added);
# TN Chief Minister's Breakfast Scheme launched 15 Sep 2022 at Madurai (Anna's birthday), classes 1-5 govt schools.
import json
S = [
("காலையில வெறும் வயித்தோட ஸ்கூலுக்குப் போற ஒரு குழந்தையை நினைச்சுப் பாருங்க. பாடம் காதுல ஏறுமா? பசி வந்தா கவனம் போயிடும். ஒரு காலத்துல தமிழ்நாட்டுல லட்சக்கணக்கான குழந்தைகள் பசியோடதான் வகுப்புல உட்கார்ந்தாங்க. அதை மாத்தின திட்டம்தான் இன்னைக்கு நம்ம கதை. சத்துணவு, அதாவது மதிய உணவுத் திட்டம்.",
 "A thin Tamil village schoolchild sitting at a wooden desk in a classroom, looking tired and hungry with head resting on hand, soft morning light through window, realistic, faces soft, no readable text.", "பசியோட பாடம் ஏறுமா?"),
("முதல்ல பிரச்சினையைப் புரிஞ்சுக்கணும். சுதந்திரத்துக்குப் பிறகும் நம்ம நாட்டுல ஏழைக் குடும்பங்கள் நிறைய இருந்துச்சு. பிள்ளைகளை பள்ளிக்கு அனுப்பறதை விட வேலைக்கு அனுப்புனா வீட்டுக்கு ஒரு வேளை சாப்பாடாவது கிடைக்கும்னு பல பெற்றோர் நினைச்சாங்க. அதனால பள்ளியில சேர்ற பிள்ளைகள் குறைவு, பாதியிலேயே நின்னுடற பிள்ளைகள் அதிகம். இதைத்தான் இடைநிற்றல்னு சொல்றோம். கல்வி வளராததுக்கு இது ஒரு பெரிய காரணம்.",
 "A poor rural Tamil family in front of a small hut, a child holding a school bag looking at his father who is carrying farm tools, dusty warm light, realistic, faces soft, no readable text.", "இடைநிற்றல் = பள்ளியை பாதியில விடுறது"),
("இந்தப் பிரச்சினைக்கு தமிழ்நாட்டுல முதல்ல தீர்வு கண்டவர் காமராஜர். 1954ல முதலமைச்சரானார். அதனால நிறைய பள்ளிக்கூடங்களைத் திறந்தார். ஆனா பள்ளி இருந்தா மட்டும் போதாது, பிள்ளைகள் வரணும். அதுக்காக 1956 வாக்கில சென்னை மாநிலப் பள்ளிகள்ல மதிய உணவுத் திட்டத்தை கொண்டு வந்தார். பசியில்லாம படிக்கட்டும்னு நினைச்சார்.",
 "A dignified portrait-style scene of an elderly Indian statesman in simple white shirt and dhoti with thick spectacles, standing in front of a new village school building, warm golden light, realistic, no readable text.", "காமராஜர் - 1956"),
("இதோட விளைவு என்ன? பள்ளியில சேர்ற பிள்ளைகளோட எண்ணிக்கை வேகமா ஏறுச்சு. காமராஜர் காலத்துலதான் தமிழ்நாட்டுல படிப்பறிவு வீதம் பெரிசா உயர ஆரம்பிச்சது. அதனாலதான் அவரைக் கல்வி வள்ளல்னு சொல்றோம். தேர்வுல காமராஜர், மதிய உணவு, 1956 இந்த மூணையும் சேர்த்து நினைவுல வச்சுக்கோங்க.",
 "Rows of cheerful Tamil schoolchildren in uniforms sitting on the floor in a line eating from steel plates in a school courtyard, warm afternoon sunlight, realistic, faces soft, no readable text.", "கல்வி வள்ளல்"),
("அடுத்த பெரிய கட்டம் 1982. அப்போ முதலமைச்சரா இருந்த எம்.ஜி.ராமச்சந்திரன் சத்துணவுத் திட்டத்தை பெரிசா விரிவுபடுத்தினார். இது வெறும் சோறு போடுற திட்டம் இல்ல, சத்தான உணவு. சோறு, பருப்பு, காய்கறின்னு கொடுத்தாங்க. கிராமங்கள்ல சத்துணவு மையங்கள் அமைக்கப்பட்டு, அங்க சமையல் செய்றவங்களா ஆயிரக்கணக்கான பெண்களுக்கு வேலை கிடைச்சது. அதாவது ஒரு திட்டம் ரெண்டு பிரச்சினையைத் தீர்த்தது. குழந்தைகளுக்கு உணவு, பெண்களுக்கு வேலை.",
 "A busy village noon meal centre kitchen with Tamil women in sarees cooking rice and sambar in large vessels, steam rising, children waiting in line with plates, warm realistic light, faces soft, no readable text.", "சத்துணவு - 1982"),
("இதுக்கு நடுவுல இந்தியா முழுவதும் இதே மாதிரி திட்டம் கொண்டு வரணும்ங்கிற பேச்சு எழுந்தது. 1995 ஆகஸ்ட் 15ம் தேதி தேசிய அளவுல தொடக்கப் பள்ளி மாணவர்களுக்கு ஊட்டச்சத்து உதவி வழங்கும் திட்டம் தொடங்கினாங்க.",
 "A map of India with a glowing national scheme symbol spreading from Tamil Nadu to other states, with small icons of rice sacks and cooked meal plates, bright educational illustration, no readable text.", "தேசியத் திட்டம் - 1995"),
("இங்கதான் நீதிமன்றம் உள்ளே வருது. உணவு உரிமை வழக்குன்னு ஒரு பிரபலமான வழக்கு இருக்கு. அதோட பேரு பி.யூ.சி.எல் எதிர் இந்திய ஒன்றியம். இதுல 2001 நவம்பர் 28ம் தேதி உச்ச நீதிமன்றம் ஒரு முக்கியமான இடைக்கால உத்தரவு போட்டது. அரசுத் தொடக்கப் பள்ளிகள்ல மாணவர்களுக்கு சமைச்ச மதிய உணவு கண்டிப்பா கொடுக்கணும்னு சொல்லுச்சு. இந்தத் தீர்ப்பை தேர்வுக்கு நிச்சயம் குறிச்சு வச்சுக்கோங்க.",
 "A grand Indian Supreme Court building exterior with the scales of justice symbol and a plate of food placed on the steps in the foreground, calm dramatic light, no readable text.", "உச்ச நீதிமன்றம் - 2001"),
("கல்விக்கும் உணவுக்கும் அரசியலமைப்பு என்ன சொல்லுது? 2002ல 86வது அரசியலமைப்புத் திருத்தம் மூலமா 21ஏ பிரிவு சேர்க்கப்பட்டது. ஆறு முதல் பதினான்கு வயது வரை உள்ள எல்லாக் குழந்தைகளுக்கும் இலவசக் கட்டாயக் கல்வி அடிப்படை உரிமை ஆச்சு. அதை நடைமுறைப்படுத்த கல்வி உரிமைச் சட்டம், 2009ல இயற்றப்பட்டு, 2010 ஏப்ரல் 1ம் தேதி நடைமுறைக்கு வந்தது.",
 "A bright classroom with a large open book and an old government law book on a table, children's hands raised eagerly, warm light, hopeful mood, faces soft, no readable text.", "21ஏ + கல்வி உரிமைச் சட்டம்"),
("அடுத்து உணவுப் பாதுகாப்பு. 2013ல தேசிய உணவுப் பாதுகாப்புச் சட்டம் வந்தது. இதன்படி கிராமப்புற மக்கள் தொகையில எழுபத்தைந்து சதவீதம் பேரும், நகர்ப்புறத்துல ஐம்பது சதவீதம் பேரும் மானிய விலையில உணவுப் பொருள் பெற உரிமை உள்ளவங்க. ஒருத்தருக்கு மாசத்துக்கு அஞ்சு கிலோ தானியம். அரிசி கிலோ மூணு ரூபாய், கோதுமை ரெண்டு ரூபாய், சிறுதானியம் ஒரு ரூபாய். மிக ஏழைக் குடும்பங்களான அந்த்யோதயா குடும்பங்களுக்கு மாசம் முப்பத்தைந்து கிலோ.",
 "A Tamil ration shop with a shopkeeper weighing rice into a bag for a woman holding a ration card, sacks of grain stacked behind, warm realistic light, faces soft, no readable text.", "உணவுப் பாதுகாப்புச் சட்டம் 2013"),
("தமிழ்நாட்டோட சிறப்பு என்னன்னா, இங்க பொது விநியோகத் திட்டம் எல்லாருக்கும் பொதுவானது. அதாவது அந்த குறிப்பிட்ட ஏழைகளுக்கு மட்டுமில்லாம, பெரும்பாலான குடும்பங்களுக்கும் ரேஷன் கடையில பொருள் கிடைக்கும். இதைத்தான் உலகளாவிய பொது விநியோக முறைன்னு சொல்வாங்க.",
 "A long line of ordinary Tamil families with ration cards at a neighbourhood ration shop on a sunny morning, orderly and calm, realistic, faces soft, no readable text.", "ரேஷன் = எல்லாருக்கும்"),
("2021ல மதிய உணவுத் திட்டத்தோட பேரு மாத்தினாங்க. இப்போ அதுக்குப் பேரு பி.எம் போஷன். செப்டம்பர் மாசம் 2021ல மத்திய அரசு இதை ஒப்புதல் கொடுத்தது. அதுல பாலவாடிகா, அதாவது தொடக்கப் பள்ளிக்கு முன்னாடி இருக்கிற குழந்தைகளையும் சேர்த்துக்கிட்டாங்க. போஷன்னா ஊட்டச்சத்துன்னு அர்த்தம். பேரு மாறினாலும் நோக்கம் அதேதான், குழந்தைகளோட ஊட்டச்சத்து.",
 "A cheerful pre-school classroom with very young Tamil children in uniforms sitting with colourful plates of hot meals, a teacher serving them with a smile, bright warm light, faces soft, no readable text.", "PM POSHAN - 2021"),
("இப்போ சமீபத்திய மாற்றத்துக்கு வருவோம். 2022 செப்டம்பர் 15ம் தேதி, அண்ணாவோட பிறந்தநாள் அன்னைக்கு, தமிழ்நாட்டுல முதலமைச்சரின் காலை உணவுத் திட்டம் மதுரையில தொடங்கியது. அரசுத் தொடக்கப் பள்ளிகள்ல ஒண்ணாம் வகுப்பு முதல் அஞ்சாம் வகுப்பு வரை படிக்கிற குழந்தைகளுக்கு, காலையிலயே சூடான சிற்றுண்டி. காரணம் என்ன? பல குழந்தைகள் வீட்டுல காலை உணவு சாப்பிடாம வர்றாங்க. சாப்பிடாம வந்தா கவனம் குறையும்ங்கிறதுதான் அடிப்படை.",
 "A Tamil government primary school morning scene, children in uniforms eating hot idli and sambar from plates in a school hall, a teacher serving, bright cheerful morning light, faces soft, no readable text.", "காலை உணவுத் திட்டம் - 2022"),
("இதையெல்லாம் தாண்டியும் சில சவால்கள் இருக்கு. உணவோட தரம், சுகாதாரம், பணம் ஒதுக்கீடு, சில இடங்கள்ல சமையல் செய்றவங்களுக்கு கிடைக்கிற சம்பளம் குறைவு, அது போக ஊட்டச்சத்துக் குறைபாடு இன்னும் முழுமையா மறையல. அதனால அரசாங்கம் திட்டம் நடத்தினா மட்டும் போதாது. தொடர்ந்து கண்காணிக்கணும், சமூகமும் பங்கெடுக்கணும்.",
 "A school inspector and a mother checking a meal vessel together in a school kitchen, thoughtful serious mood, warm light, faces soft, no readable text.", "திட்டம் இருந்தா போதாது - கண்காணிப்பு"),
("தேர்வுக்கு முக்கியமானதை ஒரு தடவை சொல்லிடறேன். மதிய உணவு: காமராஜர் காலம் 1956. சத்துணவு விரிவாக்கம்: எம்.ஜி.ஆர் 1982. தேசியத் திட்டம்: 1995 ஆகஸ்ட் 15. உச்ச நீதிமன்றம்: 2001 நவம்பர் 28, பி.யூ.சி.எல் வழக்கு. 21ஏ பிரிவு: 86வது திருத்தம் 2002. கல்வி உரிமைச் சட்டம்: 2009, நடைமுறை 2010 ஏப்ரல் 1. உணவுப் பாதுகாப்புச் சட்டம்: 2013. பி.எம் போஷன்: 2021. தமிழ்நாடு காலை உணவுத் திட்டம்: 2022 செப்டம்பர் 15, மதுரை. இந்த வரிசையை ஒரு தடவை சத்தமா சொல்லிப் பாருங்க. நாளைக்கு இன்னொரு தலைப்போட வர்றேன். வீடியோ பிடிச்சிருந்தா லைக் பண்ணுங்க, சேனலை சப்ஸ்கிரைப் பண்ணுங்க.",
 "A teacher-style illustration: a clean chalkboard with a timeline of years drawn as simple dots and a meal plate icon at the end, soft warm light, calm mood, no readable text.", "தேர்வுக்கு நினைவில்"),
]
tot=sum(len(s[0]) for s in S)
out=[]
for i,(nar,scene,text) in enumerate(S,1):
    out.append({"n":i,"nar":nar,"scene":scene,"text":text})
scenes=[(1,"curious, the hook"),(2,"serious, the problem"),(3,"warm, Kamarajar"),(5,"proud, noon meal"),(6,"clear, national scheme"),(7,"serious, the Supreme Court"),(8,"clear, rights"),(9,"steady, food security"),(11,"calm, PM POSHAN"),(12,"hopeful, breakfast scheme"),(13,"serious, challenges"),(14,"calm, exam points")]
META = {
 "title": "Mid Day Meal Scheme Tamil 🍛 காமராஜர் முதல் காலை உணவுத் திட்டம் வரை | TNPSC",
 "thumb_big": "பசியோட பாடம் ஏறுமா?", "thumb_sub": "சத்துணவு கதை | TNPSC",
 "playlist": "TNPSC நடப்பு நிகழ்வுகள் | Long Videos",
 "tags": ["Mid Day Meal Scheme Tamil", "mid day meal scheme", "சத்துணவு திட்டம்", "காமராஜர் மதிய உணவு திட்டம்", "MGR noon meal scheme", "PM POSHAN", "breakfast scheme Tamil Nadu", "முதலமைச்சரின் காலை உணவுத் திட்டம்", "National Food Security Act 2013", "PUCL vs Union of India", "Right to Education Act", "Article 21A", "TNPSC socio economic issues", "TNPSC current affairs", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Tamil", "TNPSC Bites"],
 "desc": """மதிய உணவுத் திட்டம் எப்படி வந்தது? காமராஜர் (1956), எம்.ஜி.ஆர் சத்துணவு (1982), தேசியத் திட்டம் (1995), உச்ச நீதிமன்றத்தின் உணவு உரிமை உத்தரவு (2001), கல்வி உரிமைச் சட்டம், உணவுப் பாதுகாப்புச் சட்டம் 2013, பி.எம் போஷன் (2021), தமிழ்நாடு முதலமைச்சரின் காலை உணவுத் திட்டம் (2022). TNPSC சமூக பொருளாதாரப் பிரச்சினைகள் பாடத்துக்கான எளிய தமிழ் விளக்கம்.

இந்த வீடியோவில்:
• இடைநிற்றல் என்றால் என்ன
• காமராஜரின் மதிய உணவுத் திட்டம் (1956)
• எம்.ஜி.ஆரின் சத்துணவு (1982)
• பி.யூ.சி.எல் வழக்கு: 28 நவம்பர் 2001
• 21ஏ பிரிவு (2002), கல்வி உரிமைச் சட்டம் (2009)
• தேசிய உணவுப் பாதுகாப்புச் சட்டம் 2013
• பி.எம் போஷன் (2021), காலை உணவுத் திட்டம் (15 செப்டம்பர் 2022)

TNPSC Group 1, 2, 4 தேர்வுக்கு பயனுள்ளது. தினமும் மாலை 6 மணிக்கு ஒரு புதிய TNPSC வீடியோ. SUBSCRIBE செய்யுங்கள்.

இந்த வீடியோவின் படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை.

#TNPSC #MidDayMeal #TNPSCCurrentAffairs #TNPSCBites"""}
json.dump({"title": META["title"], "meta": META, "shots": out, "scenes": scenes, "anims": {}, "thumb": [1, 3, 5], "shorts": [],
           "thumb_gen": {"titles": [], "picks": [], "sources": [], "queries": ["Midday Meal Scheme", "K. Kamaraj", "M. G. Ramachandran"],
                         "prompt": "Create a YouTube thumbnail, 16:9, high click-through, cinematic. A hungry schoolchild at a desk on one side and a steaming plate of meal on the other, with a large old photo of Kamarajar as hero. Big bold outlined yellow Tamil headline exactly: பசியோட பாடம் ஏறுமா? Modern bold Tamil font, thick dark outline, glow."},
           "exam_cards": ["மதிய உணவு: காமராஜர் 1956; சத்துணவு விரிவாக்கம்: எம்.ஜி.ஆர் 1982.",
                          "தேசியத் திட்டம்: 15 ஆகஸ்ட் 1995; உச்ச நீதிமன்றம் (PUCL): 28 நவம்பர் 2001.",
                          "21ஏ: 86வது திருத்தம் 2002; கல்வி உரிமைச் சட்டம்: 2009, நடைமுறை 1 ஏப்ரல் 2010.",
                          "உணவுப் பாதுகாப்புச் சட்டம் 2013: கிராமம் 75%, நகரம் 50%; 5 கிலோ; அந்த்யோதயா 35 கிலோ.",
                          "பி.எம் போஷன் 2021; தமிழ்நாடு காலை உணவுத் திட்டம்: 15 செப்டம்பர் 2022, மதுரை."]},
          open("tools/story/d009.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(S), "shots", tot, "chars")
