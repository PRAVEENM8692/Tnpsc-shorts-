# Builds tools/story/d004.json: daily Long video 4 - Economics: inflation, how it is measured, RBI and the repo rate.
# Facts used: inflation = sustained rise in general price level; CPI (NSO, MoSPI) and WPI (Office of Economic Adviser, Commerce Ministry); RBI set up 1 April 1935, nationalised 1 Jan 1949; RBI Act amended 2016 -> flexible inflation targeting,
# Monetary Policy Committee of six (3 RBI incl. Governor, 3 appointed by Government), target 4% with +/-2% band, CPI based; repo rate = rate at which RBI lends short-term to banks; CRR, SLR; demand-pull vs cost-push; Weimar Germany hyperinflation 1923.
import json
G = [
("curious and gripping, the hook",
 [("1923ல ஜெர்மனியில ஒரு ரொட்டியோட விலை பல பில்லியன் மார்க் ஆச்சு. மக்கள் பணத்தை பெட்டியில இல்ல, தள்ளுவண்டியில கொண்டு போய் ரொட்டி வாங்கினாங்க. சில மணி நேரத்துல பணத்தோட மதிப்பு விழுந்துக்கிட்டே இருந்தது. இதுதான் பணவீக்கம் கட்டுப்பாட்டை மீறினா நடக்கிறது. இன்னைக்கு இந்தியால இதை யார் கட்டுப்படுத்துறாங்க, எப்படி? இதைத் தெளிவா பார்க்கலாம்.",
   "A man pushing a wheelbarrow full of banknotes towards a bakery in a 1920s European street, grey cold mood, historical illustration, no readable text.", "1923: தள்ளுவண்டியில் பணம்", ""),
  ("பணவீக்கம்னா என்ன? பொருட்களோட பொதுவான விலை தொடர்ந்து உயர்ந்துகிட்டே போறது. ஒரு கடையில தக்காளி விலை ஏறுறது பணவீக்கம் இல்ல. பல பொருட்களோட விலை சேர்ந்து, தொடர்ந்து ஏறுனா அதுதான் பணவீக்கம். அதனால உங்க கையில இருக்கற ரூபாய்க்கு வாங்கற சக்தி குறையுது. உதாரணமா, போன வருஷம் நூறு ரூபாய்க்கு வாங்கின பொருளை இந்த வருஷம் நூத்தி அஞ்சு ரூபாய் கொடுத்து வாங்கினா, பணவீக்கம் ஐந்து சதவீதம்.",
   "A shopper's hands holding a few coins in front of a market stall with vegetables and grain, prices rising feel, warm light, cinematic, no readable text.", "பணவீக்கம் = பொருட்களின் விலை தொடர்ந்து ஏற்றம்", "")]),
("clear and explaining, measuring it",
 [("இதை எப்படி அளக்குறாங்க? இந்தியால ரெண்டு முக்கிய குறியீடுகள். ஒண்ணு நுகர்வோர் விலைக் குறியீடு, சுருக்கமா சிபிஐ. இது நாம கடையில வாங்கற உணவு, உடை, வீடு, மருத்துவம் மாதிரி பொருட்களோட சில்லறை விலைகளை அளக்கும். இதை புள்ளியியல் அமைச்சகத்தோட தேசிய புள்ளியியல் அலுவலகம் வெளியிடுது. இந்தக் குறியீட்டுல உணவுப் பொருட்களுக்கு அதிக எடை இருக்கு. அதனாலதான் காய்கறி, பருப்பு விலை ஏறும்போது இந்த எண் உடனே ஏறுது.",
   "A clean infographic-style illustration of a shopping basket full of rice, vegetables, cloth and medicine, soft background, no readable text.", "நுகர்வோர் விலைக் குறியீடு (CPI)", ""),
  ("இன்னொன்னு மொத்த விலைக் குறியீடு, சுருக்கமா டபிள்யூபிஐ. இது வியாபாரிகள் தங்களுக்குள்ள மொத்தமா வாங்கி விக்கிற விலையை அளக்கும். இதை வர்த்தக அமைச்சகத்தோட பொருளாதார ஆலோசகர் அலுவலகம் வெளியிடுது. ரிசர்வ் வங்கி பணவீக்க இலக்குக்கு சிபிஐ-யைத்தான் பயன்படுத்துது.",
   "A busy wholesale market with sacks of grain stacked in a warehouse, traders weighing goods, warm light, cinematic.", "மொத்த விலைக் குறியீடு (WPI)", "")]),
("calm and clear, why prices rise",
 [("உங்க பணம் காணாமல் போகுது! ரெண்டு பொதுவான காரணங்கள். ஒண்ணு தேவை இழுப்பு. மக்கள் கையில பணம் அதிகமாகி, எல்லாரும் ஒரே நேரத்துல வாங்க முயற்சி பண்ணும்போது, பொருள் குறைவா இருந்தா விலை ஏறும். இன்னொன்னு செலவு தள்ளுதல். எண்ணெய், மின்சாரம், கூலி மாதிரி உற்பத்திச் செலவு ஏறும்போது, வியாபாரிகள் அதை விலையில சேர்த்துடுவாங்க.",
   "A split illustration: on the left a crowd rushing to buy goods from a nearly empty shelf, on the right a fuel pump with rising price display and a worried factory owner, clean flat style, no readable text.", "தேவை இழுப்பு | செலவு தள்ளுதல்", ""),
  ("விலை குறைஞ்சா நல்லதா? எப்பவும் இல்ல. பொருட்களோட விலை தொடர்ந்து குறையறதுக்குப் பேர் பணவாட்டம். அப்போ வியாபாரிகளுக்கு லாபம் குறையும், வேலைகள் போகும், மக்கள் வாங்காம காத்திருப்பாங்க. 1930களோட உலகப் பெரு மந்தத்துல பல நாடுகள்ல விலைகள் இப்படித்தான் தொடர்ந்து விழுந்தன. அதனால நாட்டுக்கு மிதமான பணவீக்கம் இருக்கணும், அதிகமாவும் இருக்கக் கூடாது, குறையவும் கூடாது.",
   "A balance scale with a small rising arrow on one side and a falling arrow on the other, a calm office desk behind, soft light, cinematic, no readable text.", "பணவாட்டம் = விலை தொடர்ந்து குறைவு", "")]),
("serious, the RBI",
 [("இதைக் கட்டுப்படுத்துற பொறுப்பு இந்திய ரிசர்வ் வங்கிக்கு. இது 1935 ஏப்ரல் 1ம் தேதி தொடங்கப்பட்டது. 1949 ஜனவரி 1ம் தேதி அரசு இதைத் தன்னோட உடைமையா ஆக்கிச்சு. ரிசர்வ் வங்கி நாட்டோட வங்கிகளுக்கே வங்கி, பணம் அச்சடிக்கிறதும் அதோட வேலை. தொடக்கத்துல கொல்கத்தாவுல இருந்த இதோட தலைமையகம் 1937ல மும்பைக்கு மாறிச்சு.",
   "A grand old bank headquarters building with tall stone columns in warm evening light, calm authoritative mood, no people, cinematic.", "ரிசர்வ் வங்கி: 1 ஏப்ரல் 1935", ""),
  ("2016ல ரிசர்வ் வங்கிச் சட்டத்தைத் திருத்தி, பணவீக்க இலக்கு முறை கொண்டு வந்தாங்க. இப்போ பணவீக்கம் 4 சதவீதமா இருக்கணும்ங்கிறது இலக்கு. அது 2 சதவீதம் கூடினாலும் குறைஞ்சாலும் பரவாயில்ல, அதாவது 2 முதல் 6 சதவீதம் வரை பாதுகாப்பான எல்லை. இதை முடிவு பண்றது பணவியல் கொள்கைக் குழு. அதுல ஆறு உறுப்பினர்கள். மூணு பேர் ரிசர்வ் வங்கியிலிருந்து, ஆளுநர் உட்பட. மூணு பேரை அரசு நியமிக்கும்.",
   "A modern meeting room with six chairs around a table and a large screen showing a flat line and a band, formal mood, no people, no readable text, cinematic.", "இலக்கு 4% (±2%) | 6 உறுப்பினர் குழு", "")]),
("clear, the tools",
 [("பணவீக்கம் ஏறும்போது ரிசர்வ் வங்கி என்ன செய்யும்? முதல் கருவி ரெப்போ விகிதம். வங்கிகளுக்குக் குறுகிய காலக் கடனா ரிசர்வ் வங்கி கொடுக்கும்போது வசூலிக்கற வட்டி விகிதம் இது. ரெப்போன்னா திரும்ப வாங்கும் ஒப்பந்தம்னு அர்த்தம். இதை உயர்த்தினா வங்கிகளுக்குக் கடன் விலை கூடும். அவங்க நமக்குக் கொடுக்கற கடனுக்கும் வட்டியைக் கூட்டுவாங்க.",
   "An illustration of a central bank counter handing a bag of money to a commercial bank clerk with an interest-rate dial turned up, clean flat style, no readable text.", "ரெப்போ விகிதம்", ""),
  ("கடன் விலை கூடுனா மக்கள் வாங்கறதும், தொழிலதிபர்கள் முதலீடு பண்றதும் குறையும். தேவை குறையும். அப்போ விலை இறங்கி வரும். இதுதான் அந்தச் சங்கிலி. அதுவே பணவீக்கம் குறைவா இருந்து வளர்ச்சியை ஊக்குவிக்கணும்னா, ரெப்போ விகிதத்தைக் குறைப்பாங்க.",
   "A chain of simple icons: house loan, shop, factory and market stall connected by arrows in a clean educational style, soft background, no readable text.", "வட்டி ↑ → கடன் ↓ → தேவை ↓ → விலை ↓", ""),
  ("இன்னும் ரெண்டு கருவிகள். ஒண்ணு ரொக்க இருப்பு விகிதம், சுருக்கமா சிஆர்ஆர். வங்கிகள் தங்களோட வைப்புத் தொகையில ஒரு பகுதியை ரொக்கமா ரிசர்வ் வங்கிகிட்ட வெச்சிருக்கணும். இந்த ரொக்கத்துக்கு வங்கிகளுக்கு வட்டி கிடைக்காது. இன்னொன்னு சட்டப்பூர்வ பணப்புழக்க விகிதம், சுருக்கமா எஸ்எல்ஆர். வங்கிகள் தங்களோட வைப்புத் தொகையில ஒரு பகுதியைத் தங்கம், அரசுப் பத்திரங்கள் மாதிரி பாதுகாப்பான வடிவத்துல வெச்சிருக்கணும்.",
   "A bank vault with neatly stacked cash bundles and a safe door, a calm banker closing the door, clean illustration, no readable text.", "CRR | SLR", "")]),
("warm, what it means for you",
 [("இது நமக்கு என்ன அர்த்தம்? ஒரு வீட்டுக் கடன் வாங்கியிருக்கீங்கன்னா, ரெப்போ விகிதம் ஏறும்போது உங்க மாதத் தவணை கூடலாம். வைப்புத் தொகை வெச்சிருக்கீங்கன்னா, வட்டி கூடலாம். அதாவது ரிசர்வ் வங்கியோட ஒரு முடிவு, உங்க வீட்டு பட்ஜெட் வரை வந்து சேரும். அதனாலதான் ஒவ்வொரு முறை ரிசர்வ் வங்கி அறிவிப்பு வரும்போதும் அது செய்தியில முக்கிய இடம் பிடிக்குது.",
   "A family at a dining table in a small Indian home reviewing monthly bills and a calculator, warm evening light, thoughtful mood, no readable text, cinematic.", "ஒரு முடிவு → உங்கள் தவணை", "")]),
("calm, the close with exam points",
 [("தேர்வுக்கு நினைவு வெச்சுக்கோங்க. சிபிஐ-யை தேசிய புள்ளியியல் அலுவலகம் வெளியிடும். டபிள்யூபிஐ-யை பொருளாதார ஆலோசகர் அலுவலகம் வெளியிடும். ரிசர்வ் வங்கி 1935 ஏப்ரல் 1. 1949 ஜனவரி 1 தேசியமயம். இலக்கு 4 சதவீதம், 2 சதவீதம் கூடுதல் குறைவு. பணவியல் கொள்கைக் குழுவுல ஆறு பேர். ரெப்போ விகிதம் உயர்ந்தா கடன் விலை கூடும். இந்த எண்களை ஒரு தடவை சொல்லிப் பாருங்க.",
   "A teacher-style illustration: a clean chalkboard with a small rising line and a few dots, soft warm light, calm mood, no readable text.", "தேர்வுக்கு நினைவில் வைக்க", ""),
  ("நாளைக்கு இதே நேரம் இன்னொரு தலைப்போட வர்றேன். வீடியோ பிடிச்சிருந்தா லைக் பண்ணுங்க, சேனலை சப்ஸ்கிரைப் பண்ணுங்க.",
   "A warm friendly closing scene: a busy Indian market street at golden hour with a calm smiling atmosphere, peaceful.", "நாளை சந்திப்போம்!", "")]),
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
 "title": "உங்க பணம் காணாமல் போகுது! பணவீக்கமும் ரிசர்வ் வங்கியும் | Inflation & RBI Repo Rate in Tamil | TNPSC Economy",
 "thumb_big": "உங்க பணம் காணாமல் போகுது!", "thumb_sub": "பணவீக்கம் & ரிசர்வ் வங்கி | TNPSC Economy",
 "playlist": "TNPSC பொருளாதாரக் கதைகள் | Long Videos",
 "tags": ["TNPSC Economy", "indian economy tamil tnpsc", "tnpsc group 1 economy", "பணவீக்கம்", "Inflation in Tamil", "RBI Tamil", "ரிசர்வ் வங்கி", "Repo Rate in Tamil", "ரெப்போ விகிதம்", "CPI WPI Tamil", "Monetary Policy Committee", "CRR SLR Tamil", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Bites"],
 "desc": """விலை ஏன் ஏறுகிறது? பணவீக்கம் என்றால் என்ன, அதை எப்படி அளக்கிறார்கள், ரிசர்வ் வங்கி அதை எப்படிக் கட்டுப்படுத்துகிறது. TNPSC பொருளாதாரத் தேர்வுக்கான எளிய தமிழ் விளக்கம்.

இந்த வீடியோவில்:
• பணவீக்கம், பணவாட்டம், தேவை இழுப்பு, செலவு தள்ளுதல்
• நுகர்வோர் விலைக் குறியீடு (CPI) மற்றும் மொத்த விலைக் குறியீடு (WPI)
• ரிசர்வ் வங்கி (1935), பணவீக்க இலக்கு 4% (±2%), பணவியல் கொள்கைக் குழு
• ரெப்போ விகிதம், CRR, SLR

TNPSC Group 1, 2, 4 தேர்வுக்கு பயனுள்ளது. தினமும் மாலை 6 மணிக்கு ஒரு புதிய TNPSC வீடியோ. SUBSCRIBE செய்யுங்கள்.

இந்த வீடியோவின் படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை.

#TNPSC #TNPSCEconomy #Inflation #RBI #TNPSCBites"""}
json.dump({"title": META["title"], "meta": META, "shots": out, "scenes": scenes, "anims": {}, "thumb": [1, 7, 12], "shorts": [],
           "thumb_gen": {"titles": [], "picks": [], "sources": [], "queries": ["Reserve Bank of India Mumbai building", "vegetable market India prices", "Indian rupee notes"],
                         "prompt": "Create a YouTube thumbnail, 16:9, high click-through, cinematic. A shopper holding an almost empty cloth bag in front of a vegetable stall with a price board showing a huge red upward arrow, shocked expression, behind them the Reserve Bank building glowing in blue. Big bold outlined yellow Tamil headline exactly: உங்க பணம் காணாமல் போகுது! and a small red tag: TNPSC பொருளாதாரம்"},
           "exam_cards": ["பணவீக்கம்: பொதுவான விலை நிலை தொடர்ந்து உயர்வு. பணவாட்டம்: தொடர்ந்து குறைவு. தேவை இழுப்பு, செலவு தள்ளுதல்.",
                          "CPI: தேசிய புள்ளியியல் அலுவலகம் (புள்ளியியல் அமைச்சகம்). WPI: பொருளாதார ஆலோசகர் அலுவலகம் (வர்த்தக அமைச்சகம்). RBI இலக்கிற்கு CPI.",
                          "ரிசர்வ் வங்கி: 1 ஏப்ரல் 1935; தேசியமயம் 1 ஜனவரி 1949. 2016 சட்டத் திருத்தம்: பணவீக்க இலக்கு.",
                          "இலக்கு 4% (±2%). பணவியல் கொள்கைக் குழு: 6 உறுப்பினர் (3 RBI, 3 அரசு நியமனம்).",
                          "ரெப்போ ↑ = கடன் விலை ↑ = தேவை ↓. CRR = ரிசர்வ் வங்கியிடம் ரொக்கமாக; SLR = தங்கம், அரசுப் பத்திரம் போன்றவற்றில்."]},
          open("tools/story/d004.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(n, "shots", sum(len(s["nar"]) for s in out), "chars")
