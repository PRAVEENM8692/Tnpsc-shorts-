# Builds tools/story/d011.json: daily Long video 11 - Economics: GST (101st Amendment 2016, Art 279A, launch 1 Jul 2017, CGST/SGST/IGST, Council voting, GST 2.0 on 22 Sep 2025).
# Facts checked: GST 2.0 = 56th GST Council 3 Sep 2025, effective 22 Sep 2025, slabs 5% and 18% (12% and 28% removed) + 40% demerit rate (web-checked 25-12-2026).
import json
S = [
("நீங்க ஒரு பிஸ்கட் பாக்கெட் வாங்குறீங்க. அதுல நீங்க கட்டுற வரி ஒண்ணு இல்ல, பல வரிகள் அடங்கியிருந்தது. அந்தக் காலத்துல உற்பத்தி வரி, விற்பனை வரி, மாநில வரி, சேவை வரின்னு ஒரே பொருள் மேல வரி மேல வரி. இந்தக் குழப்பத்தை ஒரே வரியா மாத்தினதுதான் ஜி.எஸ்.டி. இன்னைக்கு அது எப்படி வந்தது, எப்படி வேலை செய்யுதுன்னு பார்க்கலாம்.",
 "A Tamil family at a small grocery shop looking at a bill with confusion, packets of biscuits and soap on the counter, warm shop light, realistic, faces soft, no readable text.", "பல வரி → ஒரே வரி"),
("ஜி.எஸ்.டி என்றால் சரக்கு மற்றும் சேவை வரி. பொருள் வாங்கும்போது, சேவை பெறும்போது நாம கட்டுற ஒரு மறைமுக வரி. மறைமுக வரின்னா என்ன? வருமான வரி மாதிரி நாமே நேரா அரசாங்கத்துக்குக் கட்டுறது இல்ல. வியாபாரி நம்மகிட்ட வசூலிச்சு, அவர் அரசாங்கத்துக்குக் கட்டுறது. இதை நேரடி வரி, மறைமுக வரின்னு தேர்வுல பிரிச்சுக் கேட்பாங்க.",
 "A split illustration: one side a salaried person paying tax directly at a counter, the other side a customer paying a shopkeeper who passes tax to the government, clear educational style, no readable text.", "மறைமுக வரி"),
("ஜி.எஸ்.டிக்கு முன்னாடி என்ன நிலைமை? மத்திய அரசு உற்பத்தி வரி, சேவை வரி வசூலிச்சது. மாநில அரசுகள் விற்பனை வரி, அதாவது வாட் வசூலிச்சன. அதோட பொழுதுபோக்கு வரி, நுழைவு வரின்னு பல. ஒரு பொருள் உற்பத்தியாகி கடைக்கு வர்றதுக்குள்ள பல தடவை வரி விழும். வரி மேல வரி விழுறதுக்கு அடுக்கு வரின்னு பேரு. இதனால விலை கூடும், கணக்கு வச்சுக்கிறதும் கஷ்டம்.",
 "A long chain of factory, warehouse, truck and shop with a tax stamp falling at every step and the product price rising step by step, flat illustration, no readable text.", "வரி மேல வரி"),
("இதை மாத்தணும்ங்கிற பேச்சு பல வருஷம் இருந்தது. 2016ல அரசியலமைப்புக்கு நூற்று ஒன்றாவது திருத்தம் கொண்டு வந்தாங்க. இதுதான் ஜி.எஸ்.டிக்கு சட்ட அடிப்படை. இந்தத் திருத்தம் மூலமா 279ஏ பிரிவு சேர்க்கப்பட்டது. அந்தப் பிரிவு ஜி.எஸ்.டி கவுன்சிலை உருவாக்குது. நூற்று ஒன்றாவது திருத்தம், 279ஏ பிரிவு. இந்த ரெண்டையும் அப்படியே நினைவு வச்சுக்கோங்க.",
 "The Indian Parliament building at dusk with a thick constitution book glowing in the foreground, formal calm mood, no readable text.", "101வது திருத்தம், 279ஏ"),
("2017 ஜூலை 1ம் தேதி ஜி.எஸ்.டி நடைமுறைக்கு வந்தது. முதல் நாள் நள்ளிரவு நாடாளுமன்ற மத்திய மண்டபத்துல ஒரு நிகழ்ச்சி நடத்தி அறிமுகப்படுத்தினாங்க. ஒரே நாடு, ஒரே வரி, ஒரே சந்தைன்னு சொன்னாங்க. அது முழுசா உண்மையா இல்லன்னு சிலர் விமர்சனம் வச்சாங்க. காரணம் சில பொருட்கள் இன்னும் ஜி.எஸ்.டிக்கு வெளியில இருக்கு. அதைக் கொஞ்சம் அப்புறம் பார்ப்போம்.",
 "A midnight ceremony hall with a grand chamber, a clock striking twelve and a glowing GST sign on a screen behind a podium, festive formal mood, faces soft, no readable text.", "1 ஜூலை 2017"),
("ஜி.எஸ்.டி ஒரே வரி இல்ல, அதுல நாலு வகை இருக்கு. மத்திய அரசு வசூலிக்கிற சி.ஜி.எஸ்.டி. மாநில அரசு வசூலிக்கிற எஸ்.ஜி.எஸ்.டி. ஒரு மாநிலத்துல இருந்து இன்னொரு மாநிலத்துக்குப் பொருள் போனா ஐ.ஜி.எஸ்.டி, அதாவது ஒருங்கிணைந்த ஜி.எஸ்.டி. யூனியன் பிரதேசங்களுக்கு யு.டி.ஜி.எஸ்.டி. ஒரே மாநிலத்துக்குள்ள விற்பனைனா சி.ஜி.எஸ்.டியும் எஸ்.ஜி.எஸ்.டியும் பாதிப் பாதி.",
 "A clear diagram of one tax bill splitting into two halves, one for the central government building and one for the state building, with a truck crossing a state border carrying a third arrow, flat style, no readable text.", "CGST + SGST + IGST + UTGST"),
("ஜி.எஸ்.டி கவுன்சில் ஒரு முக்கியமான அமைப்பு. இதோட தலைவர் மத்திய நிதியமைச்சர். மாநில நிதியமைச்சர்களும் உறுப்பினர்கள். வரி விகிதம், எந்தப் பொருளுக்கு எவ்வளவுன்னு இவங்கதான் முடிவு பண்றாங்க. வாக்கு முறை ரொம்ப முக்கியம். மத்திய அரசுக்கு மூணுல ஒரு பங்கு வாக்கு, எல்லா மாநிலங்களுக்கும் சேர்த்து மூணுல ரெண்டு பங்கு வாக்கு. ஒரு முடிவு நிறைவேற நான்குல மூணு பங்கு பெரும்பான்மை வேணும்.",
 "A round-table meeting of ministers from different states with a central chairperson, papers and a large India map, serious professional mood, faces soft, no readable text.", "GST கவுன்சில்: 3/4 பெரும்பான்மை"),
("எந்தெந்த வரிகள் ஜி.எஸ்.டிக்குள்ள வந்துச்சு? மத்திய உற்பத்தி வரி, சேவை வரி, மாநில வாட், பொழுதுபோக்கு வரி, நுழைவு வரி போன்றவை. ஆனா சில பொருட்கள் வெளியில இருக்கு. மனித நுகர்வுக்கான மது வெளியில. பெட்ரோல், டீசல், இயற்கை எரிவாயு, கச்சா எண்ணெய் விமான எரிபொருள் இதெல்லாம் இன்னும் ஜி.எஸ்.டிக்குள்ள வரல. மாநிலங்களுக்கு இதுல கிடைக்கிற வருமானம் ரொம்பப் பெரிசுங்கிறதால அவங்க தயங்குறாங்க.",
 "A fuel station with petrol pumps and a bottle shelf behind a glass wall, an arrow showing they stay outside a glowing GST circle, simple clear illustration, no readable text.", "ஜி.எஸ்.டிக்கு வெளியே சில"),
("ஜி.எஸ்.டி வந்த புதுசுல நாலு அடுக்கு இருந்தது. அஞ்சு, பன்னிரண்டு, பதினெட்டு, இருபத்தெட்டு சதவீதம். இது தவிர அத்தியாவசியப் பொருட்களுக்கு விலக்கு. பெரிய ஆடம்பரப் பொருட்கள் மேல கூடுதலா ஒரு இழப்பீட்டு செஸ். மாநிலங்களோட வருமான இழப்பை ஈடு கட்ட முதல் அஞ்சு வருஷம் மத்திய அரசு இழப்பீடு கொடுத்தது. அது 2022 ஜூன் வரைக்கும்.",
 "Four coloured stacked shelves labelled with different heights representing four tax levels, a small crate of rice and milk marked safe at the bottom, flat illustration, no readable text.", "5, 12, 18, 28"),
("2025ல பெரிய மாற்றம் வந்தது. 2025 செப்டம்பர் 3ம் தேதி நடந்த ஐம்பத்தாறாவது ஜி.எஸ்.டி கவுன்சில் கூட்டத்துல, பன்னிரண்டு, இருபத்தெட்டு சதவீத அடுக்குகளை நீக்கிட்டாங்க. இப்போ முக்கியமா ரெண்டு அடுக்குதான், அஞ்சு, பதினெட்டு சதவீதம். இது தவிர புகையிலை, ஆடம்பரப் பொருள் மாதிரி தீங்கு தருகிற பொருட்களுக்கு நாற்பது சதவீதம். இந்த மாற்றம் 2025 செப்டம்பர் 22ம் தேதி நடைமுறைக்கு வந்தது. இதை ஜி.எஸ்.டி 2.0ன்னு சொல்றாங்க.",
 "A glowing sign showing only two large numbers and one special red banner on top, a happy family and a small shopkeeper under the sign, bright optimistic mood, faces soft, no readable text.", "5% + 18% + 40%"),
("இந்த மாற்றத்துல நல்லதும் இருக்கு, விவாதமும் இருக்கு. அடுக்குகள் குறைஞ்சா கணக்கு எளிதாகும், பல பொருட்கள் விலை குறையும்னு அரசு சொல்லுது. அதே நேரம், வரி குறைஞ்சா மாநிலங்களுக்கு வருமானம் குறையுமே, அதை எப்படி சரி பண்ணுவாங்கன்னு மாநிலங்கள் கேள்வி எழுப்புறாங்க. இந்தக் கூட்டாட்சி விவாதம் தமிழ்நாடு உட்பட பல மாநிலங்கள்ள தொடருது. நிபுணர்கள் ரெண்டு பக்கமும் இருக்கு.",
 "A balanced scale with a shopping bag on one side and a state treasury chest on the other, two groups discussing at the sides, neutral calm mood, no readable text.", "நன்மையும் கேள்வியும்"),
("சாதாரண மக்களுக்கு இதுல என்ன முக்கியம்? கடையில வாங்குற பில்லுல ஜி.எஸ்.டி நம்பர் இருக்கணும். அதுல வரி தனியா காட்டியிருக்கணும். வியாபாரிகளுக்கு உள்ளீட்டு வரி வரவுன்னு ஒண்ணு இருக்கு. அதாவது அவர் பொருளுக்காக கட்டின வரியை, விற்கும்போது கட்டுற வரியில இருந்து கழிச்சுக்கலாம். இதனாலதான் வரி மேல வரி விழுற அடுக்கு வரி நிலைமை குறைஞ்சுது. இதுதான் ஜி.எஸ்.டியோட முக்கியமான பலம்.",
 "A shopkeeper handing a printed bill to a customer and a simple diagram of a tax credit arrow flowing back to the shopkeeper, warm daylight, realistic, faces soft, no readable text.", "உள்ளீட்டு வரி வரவு"),
("தேர்வுக்கு முக்கியமானதை சொல்லிடறேன். நூற்று ஒன்றாவது அரசியலமைப்புத் திருத்தம் 2016. 279ஏ பிரிவு, ஜி.எஸ்.டி கவுன்சில். ஜி.எஸ்.டி அறிமுகம் 2017 ஜூலை 1. நாலு வகை: சி.ஜி.எஸ்.டி, எஸ்.ஜி.எஸ்.டி, ஐ.ஜி.எஸ்.டி, யு.டி.ஜி.எஸ்.டி. முடிவுக்கு நான்குல மூணு பங்கு பெரும்பான்மை. மத்திய அரசு மூணுல ஒரு பங்கு, மாநிலங்கள் மூணுல ரெண்டு பங்கு வாக்கு. ஜி.எஸ்.டி 2.0: 2025 செப்டம்பர் 22, அடுக்குகள் அஞ்சு, பதினெட்டு, நாற்பது சதவீதம். இந்த வரிசையை ஒரு தடவை சத்தமா சொல்லிப் பாருங்க. நாளைக்கு இன்னொரு தலைப்போட வர்றேன். வீடியோ பிடிச்சிருந்தா லைக் பண்ணுங்க, சேனலை சப்ஸ்கிரைப் பண்ணுங்க.",
 "A teacher-style illustration: a clean chalkboard with a timeline of years drawn as simple dots and a GST rupee symbol at the end, soft warm light, calm mood, no readable text.", "தேர்வுக்கு நினைவில்"),
]
tot=sum(len(s[0]) for s in S)
out=[{"n":i,"nar":nar,"scene":scene,"text":text} for i,(nar,scene,text) in enumerate(S,1)]
scenes=[(1,"curious, the hook"),(2,"clear, indirect tax"),(3,"serious, the old mess"),(4,"clear, the amendment"),(5,"proud, the launch"),(6,"clear, four types"),(7,"serious, the Council"),(8,"clear, what is outside"),(9,"steady, old slabs"),(10,"energetic, GST 2.0"),(11,"steady, the debate"),(12,"warm, for ordinary people"),(13,"calm, exam points")]
META = {
 "title": "GST Explained Tamil 💰 ஜி.எஸ்.டி என்றால் என்ன? 2017 முதல் GST 2.0 வரை | TNPSC Economy",
 "thumb_big": "ஒரே வரி... ஆனா எத்தனை வரி?", "thumb_sub": "GST கதை | TNPSC",
 "playlist": "TNPSC நடப்பு நிகழ்வுகள் | Long Videos",
 "tags": ["GST explained Tamil", "GST in Tamil", "what is GST", "ஜி.எஸ்.டி", "GST council", "GST 2.0", "GST slabs 2025", "CGST SGST IGST", "101st amendment", "article 279A", "indirect tax", "TNPSC economy", "TNPSC current affairs", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Tamil", "TNPSC Bites"],
 "desc": """ஜி.எஸ்.டி என்றால் என்ன? 2017 ஜூலை 1 அறிமுகம், 101வது அரசியலமைப்புத் திருத்தம், 279ஏ பிரிவு, ஜி.எஸ்.டி கவுன்சில், சி.ஜி.எஸ்.டி, எஸ்.ஜி.எஸ்.டி, ஐ.ஜி.எஸ்.டி, யு.டி.ஜி.எஸ்.டி, ஜி.எஸ்.டி 2.0 (22 செப்டம்பர் 2025: 5%, 18%, 40%). TNPSC பொருளாதாரப் பாடத்துக்கான எளிய தமிழ் விளக்கம்.

இந்த வீடியோவில்:
• நேரடி வரி, மறைமுக வரி
• ஜி.எஸ்.டிக்கு முன் அடுக்கு வரி பிரச்சினை
• 101வது திருத்தம், 279ஏ, ஜி.எஸ்.டி கவுன்சில் (3/4 பெரும்பான்மை)
• 4 வகை ஜி.எஸ்.டி
• ஜி.எஸ்.டிக்கு வெளியே உள்ள பொருட்கள்
• பழைய 4 அடுக்கு மற்றும் ஜி.எஸ்.டி 2.0
• உள்ளீட்டு வரி வரவு

TNPSC Group 1, 2, 4 தேர்வுக்கு பயனுள்ளது. தினமும் மாலை 6 மணிக்கு ஒரு புதிய TNPSC வீடியோ. SUBSCRIBE செய்யுங்கள்.

இந்த வீடியோவின் படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை.

#TNPSC #GST #TNPSCEconomy #TNPSCBites"""}
json.dump({"title": META["title"], "meta": META, "shots": out, "scenes": scenes, "anims": {}, "thumb": [1, 5, 10], "shorts": [],
           "thumb_gen": {"titles": [], "picks": [], "sources": [], "queries": ["Goods and Services Tax (India)", "GST Council", "Nirmala Sitharaman"],
                         "prompt": "Create a YouTube thumbnail, 16:9, high click-through, cinematic. A shopkeeper holding a bill with a huge glowing GST symbol and many tax arrows collapsing into one, real photo of the GST Council meeting as hero. Big bold outlined yellow Tamil headline exactly: ஒரே வரி... ஆனா எத்தனை வரி? Modern bold Tamil font, thick dark outline, glow."},
           "exam_cards": ["101வது திருத்தம் 2016; 279ஏ பிரிவு: ஜி.எஸ்.டி கவுன்சில்.",
                          "அறிமுகம்: 1 ஜூலை 2017; CGST, SGST, IGST, UTGST.",
                          "கவுன்சில்: தலைவர் மத்திய நிதியமைச்சர்; மத்திய அரசு 1/3, மாநிலங்கள் 2/3 வாக்கு; முடிவுக்கு 3/4 பெரும்பான்மை.",
                          "ஜி.எஸ்.டிக்கு வெளியே: மனித நுகர்வு மது, பெட்ரோல், டீசல், கச்சா எண்ணெய், இயற்கை எரிவாயு, விமான எரிபொருள்.",
                          "ஜி.எஸ்.டி 2.0: 56வது கவுன்சில் 3 செப்டம்பர் 2025; அமல் 22 செப்டம்பர் 2025; 5%, 18%, 40%."]},
          open("tools/story/d011.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(S), "shots", tot, "chars")
