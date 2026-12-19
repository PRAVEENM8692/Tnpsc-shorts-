# Builds tools/story/d005.json: daily Long video 5 - General Science: vaccines and immunity, smallpox and polio in India.
# Facts used: Edward Jenner 1796 cowpox -> smallpox vaccine; Louis Pasteur rabies vaccine 1885; WHO declared smallpox eradicated 8 May 1980; India's last smallpox case 1975 (Assam), India declared free 1977;
# India had ~741 wild polio cases in 2009 (most in the world); last wild polio case 13 January 2011 (West Bengal); WHO certified India polio-free 27 March 2014 (South-East Asia region); Pulse Polio launched 1995;
# Covid vaccination in India began 16 January 2021; active vs passive immunity; herd immunity; antibodies made by B-lymphocytes (white blood cells).
import json
G = [
("curious and gripping, the hook",
 [("2009ல உலகத்துல அதிக போலியோ குழந்தைகள் இருந்த நாடு இந்தியா. சுமார் 740 பேர். ஆனா அஞ்சே வருஷத்துல, 2014 மார்ச் 27ம் தேதி, உலக சுகாதார நிறுவனம் இந்தியாவை போலியோ இல்லாத நாடுன்னு அறிவிச்சது. தடுப்பூசி இல்லாம இருந்திருந்தா இன்னும் எத்தனை நோய்கள் நம்மை அச்சுறுத்தியிருக்கும்னு யோசிச்சுப் பாருங்க. இது எப்படி நடந்தது? நம்ம உடம்பு ஒரு நோயை எப்படி நினைவு வெச்சுக்குது? தடுப்பூசி இதை எப்படிப் பயன்படுத்துது? பார்க்கலாம்.",
   "Many smiling Indian children lining up outside a clinic tent on a sunny day with health workers, hopeful mood, cinematic, faces soft and not detailed, no readable text.", "2009: 740 போலியோ பாதிப்பு → 2014: போலியோ இல்லாத இந்தியா", "")]),
("clear and explaining, how immunity works",
 [("நம்ம உடம்புல நோய்க்கிருமிகள் நுழையும்போது, வெள்ளை அணுக்கள் அதை எதிர்த்துப் போராடும். அதுல பி லிம்போசைட்டுன்னு ஒரு வகை அணு, ஆன்டிபாடின்னு ஒரு புரதத்தை உருவாக்கும். அந்த ஆன்டிபாடி நோய்க்கிருமியைப் பிடிச்சு அழிக்க உதவும். ஒவ்வொரு கிருமிக்கும் ஆன்டிபாடி தனித்தனியா உருவாகும், ஒரு பூட்டுக்கு ஒரு சாவி மாதிரி.",
   "A clean illustration of white blood cells releasing small Y-shaped antibodies that attach to germs in a bloodstream, educational style, no readable text.", "வெள்ளை அணுக்கள் → ஆன்டிபாடிகள்", ""),
  ("முதல் தடவை ஒரு கிருமியைச் சந்திக்கும்போது ஆன்டிபாடி உருவாக நேரம் ஆகும், அதுக்குள்ள நோய் முத்தலாம். ஆனா அந்தக் கிருமியை உடம்பு நினைவுல வெச்சுக்கும். மறுபடி அதே கிருமி வந்தா, உடனே பெரிய அளவுல ஆன்டிபாடியை உருவாக்கிடும். இதுக்குப் பேர் நினைவு எதிர்ப்பாற்றல்.",
   "A friendly diagram-style illustration of an immune cell holding a small memory card and quickly releasing many antibodies when a germ returns, no readable text, clean flat style.", "நினைவு எதிர்ப்பாற்றல்", "")]),
("calm, how a vaccine works",
 [("தடுப்பூசி இந்த நினைவு எதிர்ப்பாற்றலைத்தான் பயன்படுத்துது. நோயை உண்டாக்காத அளவுக்கு பலவீனப்படுத்தின கிருமி, அல்லது கொல்லப்பட்ட கிருமி, அல்லது கிருமியோட ஒரு சின்ன பகுதியை உடம்புல செலுத்துவாங்க. உடம்பு அதைப் பார்த்து ஆன்டிபாடி செய்து, நினைவுல வெச்சுக்கும். நிஜமான நோய் வரும்போது, உடம்பு ஏற்கனவே தயாரா இருக்கும். தடுப்பூசி போட்ட உடனே பாதுகாப்பு வராது. சில வாரங்கள் ஆகும்.",
   "A gentle illustration of a doctor's hand giving a small vaccine injection into a child's upper arm while a parent holds the child, warm clinic light, soft faces, no readable text.", "தடுப்பூசி = உடலுக்குப் பயிற்சி", ""),
  ("இதுல ரெண்டு வகை எதிர்ப்பாற்றல் இருக்கு. தடுப்பூசி போட்டு நம்ம உடம்பே ஆன்டிபாடி உருவாக்குறது, செயல்படும் எதிர்ப்பாற்றல். இது நீண்ட காலம் நிக்கும். தாய்ப்பால் மூலமா குழந்தைக்கு ஆன்டிபாடி கிடைக்கறது, செயல்படா எதிர்ப்பாற்றல். இது கொஞ்ச காலம்தான்.",
   "A mother nursing a baby with a soft glow, next to a small illustrated shield icon, warm light, calm mood, no readable text.", "செயல்படும் | செயல்படா எதிர்ப்பாற்றல்", "")]),
("amazed, the history",
 [("இதோட தொடக்கம் 1796. இங்கிலாந்து மருத்துவர் எட்வர்ட் ஜென்னர், மாடுகளுக்கு வர்ற அம்மை, மாட்டம்மைய பிடிச்ச பால்கறக்கற பெண்களுக்கு பெரியம்மை வராததை கவனிச்சார். மாட்டம்மை சீழைக் கொஞ்சம் எடுத்து ஒரு சிறுவனுக்குச் செலுத்தினார். அவனுக்குப் பெரியம்மை வரல. அதுதான் உலகத்தோட முதல் தடுப்பூசி. வாக்சின்ங்கிற வார்த்தையே, பசுவைக் குறிக்கிற லத்தீன் சொல்லான வக்கா அப்படிங்கிறதிலிருந்து வந்தது.",
   "An 18th century English countryside scene with a doctor and a farm girl by a cow, painted old-world illustration style, soft sunlight, no readable text.", "1796: எட்வர்ட் ஜென்னர், முதல் தடுப்பூசி", ""),
  ("1885ல பிரெஞ்சு அறிவியலாளர் லூயி பாஸ்டர் வெறிநாய்க்கடிக்கு தடுப்பூசி கண்டுபிடிச்சார். அதுக்குப் பிறகு காலரா, போலியோ, தட்டம்மை மாதிரி நோய்களுக்கும் தடுப்பூசிகள் வந்தது. ஒவ்வொரு தடுப்பூசியும் பல வருஷ ஆராய்ச்சியோட விளைவு.",
   "An old laboratory with glass flasks, a microscope and warm lamp light, 19th century scientific mood, no people, cinematic, no readable text.", "1885: வெறிநாய்க்கடி தடுப்பூசி", "")]),
("serious, smallpox",
 [("பெரியம்மை ஒரு காலத்துல லட்சக்கணக்கான பேரை உயிரைப் பறிச்ச நோய். தடுப்பூசியால உலகம் முழுக்க ஒழிச்சாங்க. இந்தியாவுல கடைசிப் பெரியம்மை பாதிப்பு 1975ல அசாம்ல பதிவாச்சு. 1977ல இந்தியா பெரியம்மை இல்லாத நாடுன்னு அறிவிக்கப்பட்டது. 1980 மே 8ம் தேதி உலக சுகாதார நிறுவனம் உலகத்துலயே பெரியம்மை ஒழிஞ்சதுன்னு அறிவிச்சது. மனிதர்கள் ஒழிச்ச முதல் நோய் இதுதான். இந்த வெற்றியைப் பார்த்துதான், போலியோவையும் இதே வழியில ஒழிக்க முடியும்னு உலகம் நம்பிச்சு.",
   "A symbolic illustration of a globe with a glowing green check mark and a broken dark virus shape fading away, calm hopeful mood, no readable text, clean style.", "1980: பெரியம்மை ஒழிந்தது", "")]),
("hopeful, polio",
 [("போலியோ ஒரு வைரஸ் நோய். அசுத்தமான நீர், உணவு வழியா பரவி, குழந்தைகளோட நரம்பு மண்டலத்தைத் தாக்கி, கால்களை முடமாக்கிடும். 1995ல இந்தியா பல்ஸ் போலியோ திட்டத்தைத் தொடங்கிச்சு. ஒரே நாளில் நாடு முழுக்க ஐந்து வயசுக்குக் கீழ உள்ள எல்லாக் குழந்தைகளுக்கும் சொட்டு மருந்து கொடுக்கற இயக்கம் இது.",
   "A village health worker in a small Indian street giving oral polio drops to a toddler, smiling mother beside, warm light, soft faces, no readable text, cinematic.", "1995: பல்ஸ் போலியோ", ""),
  ("மலைகளிலயும் குக்கிராமங்களிலயும் சுகாதாரப் பணியாளர்கள் வீடு வீடா போனாங்க. 2011 ஜனவரி 13ம் தேதி மேற்கு வங்காளத்துல கடைசிப் போலியோ பாதிப்பு பதிவாச்சு. மூணு வருஷம் புதுப் பாதிப்பு இல்லாததால 2014 மார்ச் 27ம் தேதி உலக சுகாதார நிறுவனம் தென்கிழக்கு ஆசியப் பகுதியோட சேர்த்து இந்தியாவைப் போலியோ இல்லாத நாடுன்னு சான்றளிச்சது.",
   "A health worker walking with a vaccine carrier box across a rural bridge and green hills, determined mood, golden light, no readable text, cinematic.", "2011: கடைசிப் பாதிப்பு | 2014: சான்றிதழ்", "")]),
("clear, herd immunity and recent",
 [("தடுப்பூசியால இன்னொரு நன்மையும் இருக்கு. ஒரு சமூகத்துல பெரும்பாலானவங்க தடுப்பூசி போட்டிருந்தா, தடுப்பூசி போடாதவங்களையும் நோய் சீக்கிரம் தாக்காது. இதுக்குக் கூட்டு எதிர்ப்பாற்றல்னு பேர். இது குறிப்பா தடுப்பூசி போட முடியாத கைக்குழந்தைகளையும், நோய் எதிர்ப்பு குறைஞ்சவங்களையும் பாதுகாக்குது. அதனால எல்லாரும் போட்டுக்கறது முக்கியம்.",
   "A diagram-style illustration of a crowd of small figures where most have green shields and a few without shields are surrounded and protected, clean educational style, no readable text.", "கூட்டு எதிர்ப்பாற்றல்", ""),
  ("2021 ஜனவரி 16ம் தேதி இந்தியாவுல கொரோனாத் தடுப்பூசி இயக்கம் தொடங்கிச்சு. கோவிஷீல்டு, கோவாக்சின் ரெண்டும் இங்க உருவாக்கப்பட்ட தடுப்பூசிகள். ஆனா நோயைப் பொறுத்து தடுப்பூசி வகை மாறும். சில தடுப்பூசிகள் ஒரே தடவை, சில தடுப்பூசிகள் பல தவணை, சில தடுப்பூசிகள் பூஸ்டர் தேவைப்படும். 1985ல தொடங்கின உலகளாவிய நோய்த்தடுப்புத் திட்டம் மூலமா, குழந்தைகளுக்கு டிப்தீரியா, டெட்டனஸ், தட்டம்மை மாதிரி நோய்களுக்கான தடுப்பூசிகள் இலவசமா கிடைக்குது.",
   "A large calm vaccination hall in India with rows of chairs and nurses preparing syringes, bright light, no faces in detail, no readable text, cinematic.", "16 ஜனவரி 2021: கொரோனா தடுப்பூசி இயக்கம்", "")]),
("calm, the close with exam points",
 [("தேர்வுக்கு நினைவு வெச்சுக்கோங்க. முதல் தடுப்பூசி 1796, எட்வர்ட் ஜென்னர். வெறிநாய்க்கடி தடுப்பூசி 1885, லூயி பாஸ்டர். உலகப் பெரியம்மை ஒழிப்பு 1980 மே 8. இந்தியாவோட கடைசிப் பெரியம்மை 1975. பல்ஸ் போலியோ 1995. கடைசிப் போலியோ பாதிப்பு 2011 ஜனவரி 13. போலியோ இல்லாத சான்று 2014 மார்ச் 27. கொரோனா தடுப்பூசி இயக்கம் 2021 ஜனவரி 16. உலகளாவிய நோய்த்தடுப்புத் திட்டம் 1985. இந்தத் தேதிகளை ஒரு தடவை சொல்லிப் பாருங்க.",
   "A teacher-style illustration: a clean chalkboard with a simple timeline line and a small syringe icon, soft warm light, calm mood, no readable text.", "தேர்வுக்கு நினைவில் வைக்க", ""),
  ("நாளைக்கு இதே நேரம் இன்னொரு தலைப்போட வர்றேன். வீடியோ பிடிச்சிருந்தா லைக் பண்ணுங்க, சேனலை சப்ஸ்கிரைப் பண்ணுங்க.",
   "A warm friendly closing scene: a smiling Indian family walking along a sunny village road, peaceful, faces soft and not detailed.", "நாளை சந்திப்போம்!", "")]),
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
 "title": "தடுப்பூசி எப்படி வேலை செய்யுது? போலியோவை இந்தியா வென்ற கதை | TNPSC Science",
 "thumb_big": "தடுப்பூசி: உண்மை என்ன?", "thumb_sub": "தடுப்பூசியும் எதிர்ப்பாற்றலும் | TNPSC Science",
 "playlist": "TNPSC அறிவியல் கதைகள் | Long Videos",
 "tags": ["TNPSC Science", "general science tamil tnpsc", "tnpsc group 1 science", "தடுப்பூசி", "Vaccines in Tamil", "போலியோ", "India polio free 2014", "Pulse Polio", "smallpox eradication", "பெரியம்மை", "Edward Jenner", "Immunity in Tamil", "கூட்டு எதிர்ப்பாற்றல்", "TNPSC Group 4", "TNPSC Group 2", "TNPSC Group 1", "TNPSC Bites"],
 "desc": """தடுப்பூசி எப்படி வேலை செய்கிறது? எதிர்ப்பாற்றல், ஆன்டிபாடிகள், ஜென்னர், பாஸ்டர், பெரியம்மை ஒழிப்பு, இந்தியாவின் போலியோ வெற்றி (2014). TNPSC அறிவியல் தேர்வுக்கான எளிய தமிழ் விளக்கம்.

இந்த வீடியோவில்:
• ஆன்டிபாடிகள், நினைவு எதிர்ப்பாற்றல், செயல்படும் மற்றும் செயல்படா எதிர்ப்பாற்றல்
• 1796 எட்வர்ட் ஜென்னர், 1885 லூயி பாஸ்டர்
• பெரியம்மை ஒழிப்பு (1980), இந்தியாவின் கடைசி பாதிப்பு (1975)
• பல்ஸ் போலியோ (1995), கடைசிப் பாதிப்பு (2011), போலியோ இல்லாத சான்று (27 மார்ச் 2014)
• கூட்டு எதிர்ப்பாற்றல், கொரோனா தடுப்பூசி இயக்கம் (16 ஜனவரி 2021)

TNPSC Group 1, 2, 4 தேர்வுக்கு பயனுள்ளது. தினமும் மாலை 6 மணிக்கு ஒரு புதிய TNPSC வீடியோ. SUBSCRIBE செய்யுங்கள்.

இந்த வீடியோவின் படங்களும் குரலும் AI மூலம் உருவாக்கப்பட்டவை.

#TNPSC #TNPSCScience #Polio #Vaccine #TNPSCBites"""}
json.dump({"title": META["title"], "meta": META, "shots": out, "scenes": scenes, "anims": {}, "thumb": [1, 7, 12], "shorts": [],
           "thumb_gen": {"titles": [], "picks": [], "sources": [], "queries": ["polio vaccination India children", "oral polio vaccine drops", "vaccine syringe"],
                         "prompt": "Create a YouTube thumbnail, 16:9, high click-through, cinematic. A giant glowing green shield with a white drop of oral vaccine in front of a map of India, behind it a row of cheerful Indian children, a red broken chain at the bottom. Big bold outlined yellow Tamil headline exactly: தடுப்பூசி: உண்மை என்ன? and a small red tag: TNPSC அறிவியல்"},
           "exam_cards": ["முதல் தடுப்பூசி 1796: எட்வர்ட் ஜென்னர் (மாட்டம்மை → பெரியம்மை). வெறிநாய்க்கடி தடுப்பூசி 1885: லூயி பாஸ்டர்.",
                          "ஆன்டிபாடி: பி லிம்போசைட்டுகள் உருவாக்கும் புரதம். செயல்படும் எதிர்ப்பாற்றல் = தடுப்பூசி; செயல்படா = தாய்ப்பால்.",
                          "பெரியம்மை: இந்தியாவில் கடைசி பாதிப்பு 1975 (அசாம்); உலக ஒழிப்பு அறிவிப்பு 8 மே 1980.",
                          "பல்ஸ் போலியோ 1995; கடைசிப் போலியோ பாதிப்பு 13 ஜனவரி 2011 (மே.வங்கம்); சான்று 27 மார்ச் 2014.",
                          "கூட்டு எதிர்ப்பாற்றல்; கொரோனா தடுப்பூசி இயக்கம் 16 ஜனவரி 2021."]},
          open("tools/story/d005.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(n, "shots", sum(len(s["nar"]) for s in out), "chars")
