# Builds tools/story/d015.json: daily Long video 15 - TN Administration: Panchayat Raj in Tamil Nadu (73rd Amendment 24 Apr 1993, TN Panchayats Act 1994, gram sabha 6 times a year; web-checked 25-12-2026).
# Facts checked: NITI Aayog National MPI: 2015-16 24.85% -> 2019-21 14.96%, 13.5 crore escaped, TN 4.76 -> 2.20, Kerala 0.55, Bihar 33.76; 12 indicators (web-checked 25-12-2026).
import json
S = [
("ஒருத்தரை ஏழைன்னு எப்படி முடிவு பண்றாங்க? வெறும் வருமானத்தை மட்டும் பாத்தா போதுமா? கையில பணம் இருந்தாலும் வீட்டுல கழிப்பறை இல்லை, பிள்ளை பள்ளிக்குப் போகல, சமையலுக்கு நல்ல எரிபொருள் இல்லன்னா அவங்க நல்லா வாழுறாங்கன்னு சொல்ல முடியுமா? இதைத்தான் பல பரிமாண வறுமை குறியீடு, அதாவது எம்.பி.ஐ, பார்க்குது.",
 "A modest rural Tamil family home with a mother cooking on a wood stove and a child studying outside, warm light, realistic, faces soft, no readable text.", "வறுமை என்றால்?"),
("பழைய முறையில வருமானம், செலவு அடிப்படையில வறுமைக் கோடு போடுவாங்க. ஆனா வறுமை பணம் மட்டும் இல்ல. உடல்நலம், படிப்பு, வாழ்க்கைத் தரம்னு பல பகுதிகள்ல ஒருத்தர் பின்தங்கியிருக்கலாம். இந்த எல்லாத்தையும் சேர்த்துப் பார்க்கிற முறைக்குப் பேரு பல பரிமாண வறுமை. உதாரணமா, ஒரு குடும்பத்துக்கு வருமானம் கொஞ்சம் இருக்கலாம். ஆனா சுத்தமான குடிநீரும், கழிப்பறையும், மின்சாரமும் இல்லன்னா அந்தக் குடும்பம் இந்த முறையில வறுமையில இருக்குன்னு கணக்கு.",
 "A balance with money on one side and health, school books and a house on the other side, flat clean illustration, no readable text.", "வருமானம் மட்டும் போதாது"),
("இதுக்கு முன்னாடி இந்தியாவுல வறுமைக் கோடு திட்டக் குழு காலத்துல கணக்கிடப்பட்டது. டெண்டுல்கர் குழு 2011-12க்கு வறுமை விகிதம் சுமார் 21.9 சதவீதம்னு சொன்னது. ரங்கராஜன் குழு வேற வழியில கணக்கிட்டு அதிகமா காட்டியது. அதாவது வறுமையை எப்படி அளக்கிறோம்கிறதுலயே கருத்து வேறுபாடு இருந்தது. அதனாலதான் பல பரிமாண முறைக்கு முக்கியத்துவம் கூடிச்சு.",
 "Old government files and a committee table with a calculator and charts, muted tones, realistic, faces soft, no readable text.", "டெண்டுல்கர், ரங்கராஜன்"),
("இந்தியாவுல இதை நிதி ஆயோக் வெளியிடுது. தேசிய பல பரிமாண வறுமைக் குறியீடு. இதை உருவாக்க ஐக்கிய நாடுகள் வளர்ச்சித் திட்டம், ஆக்ஸ்ஃபோர்டு வறுமை மனிதவள வளர்ச்சி முன்முயற்சி ஆகியவை உதவின. முதல் அறிக்கை 2021ல வந்தது. 'முன்னேற்ற மதிப்பாய்வு 2023'னு ரெண்டாவது அறிக்கை 2023 ஜூலையில வந்தது.",
 "A government think-tank office with analysts reviewing a report with charts on a large screen, realistic, faces soft, no readable text.", "நிதி ஆயோக் அறிக்கை"),
("இதுல மூணு பகுதிகள். உடல்நலம், கல்வி, வாழ்க்கைத் தரம். இந்த மூணுக்கும் சம எடை. மொத்தம் 12 குறிகாட்டிகள். சர்வதேசக் குறியீட்டுல 10 குறிகாட்டிகள்தான். இந்தியா ரெண்டைச் சேர்த்திருக்கு. தாய்மார் நலம், வங்கிக் கணக்கு. தேர்வுல இந்த 3 பகுதியும் 12 குறிகாட்டியும் அடிக்கடி கேட்கப்படுது.",
 "Three tall pillars labelled by icons for health, education and living standard with twelve small lights above them, flat illustration, no readable text.", "3 பரிமாணம், 12 குறிகாட்டி"),
("உடல்நலத்துல ஊட்டச்சத்து, குழந்தை மற்றும் இளம் வயது இறப்பு, தாய்மார் நலம். கல்வியில பள்ளிக் கல்வி ஆண்டுகள், பள்ளிக்கு வருகை. வாழ்க்கைத் தரத்துல சமையல் எரிபொருள், சுகாதாரம், குடிநீர், மின்சாரம், வீடு, சொத்துகள், வங்கிக் கணக்கு. இவற்றுல மூணுல ஒரு பங்கு எடைக்கு மேல பின்தங்கினா, அந்தக் குடும்பம் பல பரிமாண வறுமையில இருக்குன்னு கணக்கு.",
 "A checklist-like panel of household icons such as a gas stove, a toilet, a tap, a light bulb and a house, flat illustration, no readable text.", "என்னென்ன குறிகாட்டிகள்"),
("இப்போ முடிவு என்ன? 2015-16ல இந்தியாவுல 24.85 சதவீதம் மக்கள் பல பரிமாண வறுமையில இருந்தாங்க. 2019-21ல அது 14.96 சதவீதமா குறைஞ்சது. அதாவது சுமார் 13.5 கோடி பேர் வறுமையில இருந்து வெளியே வந்தாங்கன்னு அறிக்கை சொல்லுது. சமையல் எரிபொருள், சுகாதாரம், மின்சாரம் போன்ற வாழ்க்கைத் தர குறிகாட்டிகள் இதுக்கு அதிகம் உதவினன்னு சொல்றாங்க.",
 "A line chart going steadily down with a happy family and a rising sun in the background, bright hopeful mood, faces soft, no readable text.", "24.85% → 14.96%"),
("மாநிலங்கள் வாரியா பார்த்தா வித்தியாசம் பெரிசு. அதிக வறுமை இருக்கிற மாநிலம் பீகார், 33.76 சதவீதம். அடுத்து ஜார்க்கண்ட், 28.81. மேகாலயா, 27.79. குறைவான வறுமை உள்ள மாநிலம் கேரளா, வெறும் 0.55 சதவீதம். கோவா 0.84. இந்த மாநில வரிசைகள் தேர்வுல நேரடியா கேட்கப்படும்.",
 "A map of India with colour shades from dark to light showing high and low poverty regions, flat infographic style, no readable text.", "மாநில வித்தியாசம்"),
("தமிழ்நாடு எங்க இருக்கு? 2015-16ல தமிழ்நாட்டுல 4.76 சதவீதம். 2019-21ல 2.20 சதவீதமா குறைஞ்சது. அதாவது பாதிக்கு மேல குறைஞ்சிருக்கு. இந்தியாவுல மிகக் குறைவான வறுமை உள்ள மாநிலங்கள்ல தமிழ்நாடும் ஒண்ணு. பள்ளி மதிய உணவுத் திட்டம், ரேஷன் அமைப்பு, காலை உணவு, மருத்துவ வசதிகள் இதுக்கு பங்களிச்சதா நிபுணர்கள் சொல்றாங்க.",
 "A Tamil Nadu village with a ration shop, a school and a primary health centre in the same frame, daylight, realistic, faces soft, no readable text.", "தமிழ்நாடு 2.20%"),
("ஆனா வறுமை குறைஞ்சதுங்கிறது ஒரு பக்கம்தான். வறுமையோட தீவிரம்னு இன்னொரு அளவு இருக்கு. ஏழைகள் சராசரியா எவ்வளவு குறிகாட்டிகள்ல பின்தங்கியிருக்காங்கன்னு அது சொல்லும். 2019-21ல இந்தியாவுல இது 44.39 சதவீதம். அதனால எவ்வளவு பேர் வெளியே வந்தாங்கங்கிறதோட, உள்ளே இருக்கிறவங்க எவ்வளவு ஆழத்துல இருக்காங்கங்கிறதையும் பாக்கணும்.",
 "Two overlapping circles showing how many are poor and how deep the poverty is, simple educational diagram, no readable text.", "வறுமையின் தீவிரம்"),
("இந்த அளவீடுகளுக்கு சில விமர்சனங்களும் இருக்கு. இந்த முடிவுகள் குடும்பக் கணக்கெடுப்பு தரவுல இருந்து வருது. அதனால வருமானம், நுகர்வு, பணவீக்கத்தால ஏற்படுற பாதிப்புகள் இதுல முழுசா தெரியாதுன்னு சில நிபுணர்கள் சொல்றாங்க. ஆனா அரசு தரப்பு, இது வாழ்க்கையோட பல முகங்களைக் காட்டுற நல்ல கருவின்னு சொல்லுது. ரெண்டு கருத்தையும் தெரிஞ்சு வச்சுக்கலாம்.",
 "A researcher with a magnifying glass over a survey form and a data chart, neutral mood, realistic, faces soft, no readable text.", "இரு பார்வைகள்"),
("இந்தத் தகவல் ஏன் முக்கியம்? எந்தப் பகுதில யாருக்கு உதவி வேணும்னு திட்டம் போட இது உதவுது. மாவட்ட அளவிலும் கணக்கு போட முடியும். அதனால அரசு அங்க கவனம் செலுத்த முடியும். நிலையான வளர்ச்சி இலக்கு ஒண்ணு, அனைத்து வடிவ வறுமையையும் ஒழிக்கிறது. அதுக்கு இந்த எம்.பி.ஐ ஒரு கருவி.",
 "A district-level map with highlighted areas and a team planning welfare schemes around a table, realistic, faces soft, no readable text.", "ஏன் முக்கியம்"),
("தேர்வுக்கு நினைவுல வச்சுக்கோங்க. தேசிய எம்.பி.ஐ, நிதி ஆயோக். 3 பரிமாணம், 12 குறிகாட்டி. 2015-16ல 24.85 சதவீதம், 2019-21ல 14.96 சதவீதம், 13.5 கோடி பேர் வெளியே. கேரளா 0.55 குறைவு, பீகார் 33.76 அதிகம். தமிழ்நாடு 4.76ல இருந்து 2.20. வீடியோ பிடிச்சிருந்தா லைக் பண்ணுங்க, சேனலை சப்ஸ்கிரைப் பண்ணுங்க.",
 "A chalkboard with a small bar chart and the number of crore people, soft warm light, calm, no readable text.", "தேர்வுக்கு நினைவில்"),
]
tot=sum(len(s[0]) for s in S)
out=[{"n":i,"nar":nar,"scene":scene,"text":text} for i,(nar,scene,text) in enumerate(S,1)]
scenes=[(1,"curious, the hook"),(2,"clear, indirect tax"),(3,"serious, the old mess"),(4,"clear, the amendment"),(5,"proud, the launch"),(6,"clear, four types"),(7,"serious, the Council"),(8,"clear, what is outside"),(9,"steady, old slabs"),(10,"energetic, GST 2.0"),(11,"steady, the debate"),(12,"warm, for ordinary people"),(13,"calm, exam points")]
META = {
 "title": "Poverty in India Tamil 📉 வறுமை எப்படி கணக்கிடப்படுது? MPI | TNPSC Socio-Economic",
 "thumb_big": "13.5 கோடி பேர் ஏழ்மையை வென்றார்களா?", "thumb_sub": "MPI கதை | TNPSC",
 "playlist": "TNPSC நடப்பு நிகழ்வுகள் | Long Videos",
 "tags": ["Multidimensional Poverty Index Tamil", "MPI Tamil", "NITI Aayog poverty", "poverty in India Tamil", "வறுமை", "பல பரிமாண வறுமை", "Tamil Nadu poverty", "TNPSC socio economic issues", "TNPSC current affairs", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Tamil", "TNPSC Bites"],
 "desc": """தேசிய பல பரிமாண வறுமைக் குறியீடு (MPI): நிதி ஆயோக், 3 பரிமாணம், 12 குறிகாட்டிகள், 2015-16ல் 24.85% இருந்த வறுமை 2019-21ல் 14.96% ஆக குறைவு, தமிழ்நாடு 4.76% இலிருந்து 2.20% . TNPSC சமூக பொருளாதாரப் பிரச்சினைகள் பகுதிக்கான எளிய விளக்கம்.

இந்த வீடியோவில்:
• வறுமை எப்படி கணக்கிடப்படுது
• 3 பரிமாணம், 12 குறிகாட்டிகள்
• 24.85% இலிருந்து 14.96%
• மாநில ஒப்பீடு: கேரளா, பீகார், தமிழ்நாடு
• வறுமையின் தீவிரம், விமர்சனங்கள்

TNPSC Group 1, 2, 4 தேர்வுக்கு பயனுள்ளது. தினமும் மாலை 6 மணிக்கு ஒரு புதிய TNPSC வீடியோ. SUBSCRIBE செய்யுங்கள்.

இந்த வீடியோவின் படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை.

#TNPSC #MPI #Poverty #TNPSCBites"""}
json.dump({"title": META["title"], "meta": META, "shots": out, "scenes": scenes, "anims": {}, "thumb": [1, 6, 8], "shorts": [],
           "thumb_gen": {"titles": [], "picks": [], "sources": [], "queries": ["Multidimensional poverty index", "NITI Aayog", "Poverty in India"],
                         "prompt": "Create a YouTube thumbnail, 16:9, high click-through, cinematic. A real photo of a rural Indian family at home as hero, a falling arrow graph behind, bold outlined yellow Tamil headline exactly: 13.5 கோடி பேர் ஏழ்மையை வென்றார்களா? Modern bold Tamil font, thick dark outline."},
           "exam_cards": ["தேசிய MPI: நிதி ஆயோக்; 3 பரிமாணம்: உடல்நலம், கல்வி, வாழ்க்கைத் தரம்; 12 குறிகாட்டிகள்.", "இந்தியா: 24.85% (2015-16) → 14.96% (2019-21); சுமார் 13.5 கோடி பேர் வெளியே.", "கேரளா 0.55% குறைவு; பீகார் 33.76% அதிகம்.", "தமிழ்நாடு: 4.76% → 2.20%.", "இந்தியா சேர்த்த 2 குறிகாட்டிகள்: தாய்மார் நலம், வங்கிக் கணக்கு."]},
          open("tools/story/d015.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(S), "shots", tot, "chars")
