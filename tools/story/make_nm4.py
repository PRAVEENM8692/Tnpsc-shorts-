# Builds tools/story/nm4.json: Indian National Movement series, part 4 - Gandhi era (approved 2026-12-01, "ஸ்கிரிப்ட் ஓகே").
# Facts checked 2026-12-01: Wikiwand Champaran Satyagraha (1917, Raj Kumar Shukla, indigo on part of land, Gandhi defies leave order = first civil disobedience in India, inquiry commission, 25% refund, Teenkathia ended, Rajendra Prasad);
# Wikiwand Jallianwala Bagh (13.4.1919 Baisakhi, ~50 troops under Dyer, ~10 min, 1,650 rounds, Hunter Commission 379 dead, Congress ~1,000, Tagore renounced knighthood 31.5.1919, Udham Singh shot O'Dwyer 13.3.1940);
# Wikiwand Rowlatt Satyagraha (Act 18.3.1919); Britannica non-cooperation (Congress Calcutta Sept 1920, launched Dec 1920, boycotts, titles, Chauri Chaura Feb 1922, Gandhi arrested Mar 1922);
# mkgandhi.org Madurai loincloth (22.9.1921, train from Madras, khadi too dear, loincloth for rest of life); Chauri Chaura 4.2.1922, about 22 policemen (sources vary), suspended 12.2.1922.
# Hartal 6 April 1919, Gokhale's advice, 6-year sentence: general history, not on the fetched pages.
import json
C = {
 "GAN": "young Mohandas Gandhi in 1915, a thin Indian lawyer with a round face, a small moustache, wearing a Kathiawadi turban and a plain long coat",
 "SHU": "Raj Kumar Shukla, a poor middle-aged Bihari farmer in a faded dhoti and a thin shawl, with a tired kind face and folded hands",
 "DYE": "a stern British general in a khaki uniform and pith helmet on an elevated spot, giving a cold order",
 "BAG": "Jallianwala Bagh, a walled public garden in Amritsar with high brick walls, a narrow entrance and a crowd of thousands of men, women and children in colourful Punjabi clothes",
 "MAD": "Mahatma Gandhi in 1921, a thin elderly man with round spectacles and a shaved head wearing only a simple white loincloth and a shawl, smiling kindly",
}
G = [
("curious and warm, the hook",
 [("1915 ஜனவரி. தென் ஆப்பிரிக்காவிலிருந்து காந்தி இந்தியா திரும்பினார். அரசியல் குருவான கோகலே ஒரு அறிவுரை சொன்னார்: முதல்ல ஒரு வருஷம் நாடு முழுக்க சுத்திப் பாரு, பேசாத, கேட்டுக்கோ. அவர் அப்படியே செய்தார்.", "{GAN}, stepping off a steamship at the Bombay harbour with a small bag, a crowd waiting, morning light.", "காந்தி இந்தியா வந்தார்", "")]),
("steady and proud, Champaran",
 [("1917, பீகார், சம்பாரண். ராஜ்குமார் சுக்லா என்ற ஒரு எளிய விவசாயி காந்தியைத் தேடி வந்து அழைச்சார். காரணம்: விவசாயிகளை தங்கள் நிலத்தின் ஒரு பகுதியில் கட்டாயமா அவுரி, அதாவது இண்டிகோ பயிரிட வைக்கிற முறை. இதுக்குப் பேர் தீன்கதியா முறை.", "{SHU}, with blue indigo plants in a field behind him, pleading to a thoughtful {GAN}.", "சம்பாரண், 1917", ""),
  ("காந்தி ஊருக்குள்ள வந்ததும் அதிகாரிகள் வெளியேறுன்னு உத்தரவு போட்டாங்க. காந்தி மறுத்தார், தண்டனை வந்தாலும் ஏத்துக்கத் தயார்னு சொன்னார். இந்தியாவில் அவர் செய்த முதல் சட்ட மறுப்பு இதுதான். ராஜேந்திர பிரசாத் போன்றவங்க துணை நின்னாங்க.", "A British officer pointing at the door of a station while a calm {GAN} stands firm, villagers watching from behind.", "முதல் சட்ட மறுப்பு", ""),
  ("விசாரணைக் குழு அமைஞ்சது, காந்தியும் அதில் உறுப்பினர். முடிவு: தோட்ட முதலாளிகள் வசூலிச்ச பணத்தில 25 சதவீதத்தை திருப்பிக் கொடுக்கணும், தீன்கதியா முறை ஒழியணும். இந்தியாவின் முதல் சத்தியாகிரகம் வென்றது.", "Joyful Bihari farmers celebrating in an indigo field, tossing turbans in the air, golden sunrise.", "முதல் சத்தியாகிரகம் வெற்றி", "")]),
("tense, the Rowlatt Act",
 [("1919 மார்ச் 18, ரௌலட் சட்டம். அரசியல் கைதிகளின் உரிமைகளைப் பறிக்கிற சட்டம். காந்தி நாடு தழுவிய வேலைநிறுத்தத்துக்கு அழைப்பு விடுத்தார். ஏப்ரல் 6 அன்று நாடே அமைதியா நின்னது.", "A silent Indian city street with all shops closed and shutters down, a few people standing quietly, midday light.", "ரௌலட் சட்டம்", "")]),
("sombre and dramatic, Jallianwala Bagh",
 [("1919 ஏப்ரல் 13. அமிர்தசரஸ், ஜாலியன்வாலா பாக். பைசாகி திருவிழா நாள், ஆயிரக்கணக்கானோர் ரௌலட் சட்டத்தை எதிர்த்துக் கூடியிருந்தாங்க.", "{BAG}, peaceful and sunny before the tragedy.", "ஜாலியன்வாலா பாக்", ""),
  ("ஜெனரல் டயர் சுமார் 50 வீரர்களோட வந்து, வெளியேற வழி கொடுக்காம சுடச் சொன்னார். சுமார் 10 நிமிஷம், 1,650 தோட்டாக்கள்.", "{DYE}, soldiers lining up at the narrow garden entrance with rifles raised, dust and shadows, dark dramatic light.", "1,650 தோட்டாக்கள்", ""),
  ("அரசு கணக்கு: 379 பேர் மரணம். காங்கிரஸ் கணக்கு: சுமார் 1,000. டயர் சொன்ன காரணம் அதிர்ச்சி: கூட்டத்தைக் கலைக்க இல்ல, இந்தியர்களுக்குப் பாடம் கற்பிக்க!", "A silent empty Jallianwala Bagh at dusk with a single burning lamp on the ground and bullet marks on the old wall, grey sad light.", "379 vs 1,000", ""),
  ("தாகூர் தன் சர் பட்டத்தையே திருப்பிக் கொடுத்தார். ஒரு சுவாரசியம்: 21 வருஷம் கழிச்சு, 1940-ல உத்தம் சிங் லண்டனில் அன்றைய பஞ்சாப் ஆளுநர் மைக்கேல் ஓ'ட்வயரை சுட்டுக் கொன்றார்.", "Rabindranath Tagore, an elderly man with a long white beard and a white robe, tearing up a letter at his desk, a medal on the table, moody light.", "தாகூர் பட்டம் துறந்தார்", "")]),
("energetic, non-cooperation",
 [("1920 செப்டம்பர், கல்கத்தா காங்கிரஸ். ஒத்துழையாமை இயக்கம் அறிவிக்கப்பட்டது, டிசம்பரில் தொடங்கியது.", "A Congress meeting hall in Calcutta in 1920 with thousands of delegates standing and cheering, banners hanging.", "ஒத்துழையாமை இயக்கம்", ""),
  ("திட்டம்: அரசு பள்ளி, நீதிமன்றம், வேலை, வெளிநாட்டுத் துணி எல்லாத்தையும் புறக்கணி. பட்டங்களைத் திருப்பிக் கொடு. கதர் நூற்று உடுத்து. கலீபாவுக்கு ஆதரவான கிலாபத் இயக்கத்தையும் காந்தி இணைச்சுக்கிட்டார்.", "Indians burning a pile of foreign cloth in a street, others spinning khadi on charkhas, a crowd of Hindu and Muslim men standing together.", "புறக்கணிப்பு + கதர்", "")]),
("warm and moving, Madurai",
 [("இப்போ தமிழ்நாடு. 1921 செப்டம்பர் 22. மதுரை. சென்னையிலிருந்து மதுரைக்கு ரயில்ல வந்த காந்தி, வெளிநாட்டுத் துணி போட்ட பயணிகளிடம் கதர் வாங்குங்கன்னு சொன்னார். அவங்க சொன்னாங்க: கதர் விலை அதிகம், எங்களால வாங்க முடியாது.", "Inside an old Indian third-class train compartment, a thin man with spectacles in a white khadi shawl talking gently to poor passengers in foreign-style clothes, warm evening light through the window.", "மதுரைக்கு ரயிலில்", ""),
  ("லட்சக்கணக்கான இந்தியர்கள் இடுப்புத் துணி மட்டும்தான் அணிய முடியுதுன்னு அவர் புரிஞ்சுகிட்டார். அடுத்த நாள் காலை மதுரைல மேல்சட்டை, தொப்பியை விட்டார். வெறும் வேட்டி மட்டும். அதுதான் அவரோட அடையாளமா, வாழ்நாள் முழுக்க நிலைச்சது.", "{MAD}, standing on a Madurai street with the Meenakshi temple tower behind him, a surprised crowd looking on, morning light.", "மதுரையில் மாறிய காந்தி", ""),
  ("மகாத்மாவோட ஆடை மாறியது ஒரு தமிழ் மண்ணில்!", "{MAD}, walking along a Tamil village road with farmers following him, golden sunrise, peaceful mood.", "தமிழ் மண்ணில்!", "")]),
("sad and reflective, Chauri Chaura",
 [("1922 பிப்ரவரி 4, உத்தரப் பிரதேசம், சௌரி சௌரா. மதுக்கடை மறியல் செய்த தொண்டர்கள் மேல போலீஸ் தாக்கியது. கோபமடைந்த கூட்டம் போலீஸ் நிலையத்துக்கு தீ வைத்தது, உள்ளே சுமார் 22 போலீசார் இறந்தாங்க.", "A small village police station on fire at night with an angry crowd outside, dark smoke, orange glow.", "சௌரி சௌரா", ""),
  ("காந்தி வருந்தினார். பிப்ரவரி 12 அன்று, நாடே எழுந்து நின்ன நேரத்தில, இயக்கத்தையே நிறுத்தினார். அகிம்சை இல்லாத வெற்றி தனக்கு வேண்டாம்னு சொன்னார். மார்ச் 1922, கைது, 6 ஆண்டு சிறை.", "{MAD}, seated in a simple room with his head bowed in sorrow, a charkha beside him, a single oil lamp.", "இயக்கம் நிறுத்தம்", "")]),
("hopeful, the bridge",
 [("இயக்கம் நின்னது. ஆனா நாடு அதுக்குள்ள மாறிடுச்சு. இனி அடுத்து என்ன? ஒரு சிட்டிகை உப்பு, ஒரு பேரரசையே ஆட்டப் போகுது. அடுத்த பகுதியில.", "A small pile of white salt on a wooden table glowing in a ray of light, the sea waves in the blurred background.", "அடுத்த பகுதி", "")]),
("calm, the close",
 [("தேர்வுக்கு நினைவு வச்சுக்கோங்க. சம்பாரண், 1917. ரௌலட் சட்டம், 18 மார்ச் 1919. ஜாலியன்வாலா பாக், 13 ஏப்ரல் 1919. ஒத்துழையாமை, 1920. சௌரி சௌரா, 4 பிப்ரவரி 1922. சேனலை சப்ஸ்கிரைப் பண்ணுங்க.", "A glowing chalk-style notice with five short golden tags beside a spinning wheel and a lit lamp, warm light.", "தேர்வு குறிப்பு", "")]),
]
out, scenes, n = [], [], 0
for feel, shots in G:
    scenes.append((n + 1, feel))
    for nar, scene, text, anim in shots:
        n += 1
        for k, v in sorted(C.items(), key=lambda kv: -len(kv[0])):
            scene = scene.replace("{" + k + "}", v)
        shot = {"n": n, "nar": nar, "scene": scene, "text": "" if anim else text}
        if anim:
            shot["anim"] = anim
        out.append(shot)
def first(prefix):
    return next(s["n"] for s in out if s["nar"].startswith(prefix))
thumb = [first("இப்போ தமிழ்நாடு"), first("லட்சக்கணக்கான"), first("1919 ஏப்ரல் 13")]
json.dump({"title": "மதுரையில் மாறிய காந்தி! – தேசிய இயக்கம் பகுதி 4", "shots": out, "scenes": scenes, "anims": {}, "thumb": thumb,
           "shorts": [[first("காந்தி ஊருக்குள்ள"), first("விசாரணைக் குழு"), "காந்தியின் முதல் சத்தியாகிரகம்!", "சம்பாரண் 1917"],
                      [first("1919 ஏப்ரல் 13"), first("அரசு கணக்கு"), "ஜாலியன்வாலா பாக் படுகொலை", "1,650 தோட்டாக்கள்"],
                      [first("இப்போ தமிழ்நாடு"), first("மகாத்மாவோட"), "மதுரையில் மாறிய காந்தி!", "வேட்டி மட்டும்"]],
           "exam_cards": [
             "சம்பாரண் சத்தியாகிரகம்: 1917, பீகார்; இந்தியாவில் காந்தியின் முதல் சத்தியாகிரகம்; தீன்கதியா முறை ஒழிப்பு; அழைத்தவர் ராஜ்குமார் சுக்லா.",
             "ரௌலட் சட்டம்: 18.3.1919; வேலைநிறுத்தம் 6.4.1919.",
             "ஜாலியன்வாலா பாக்: 13.4.1919, அமிர்தசரஸ்; ஜெனரல் டயர்; ஹண்டர் குழு (அரசு கணக்கு 379 பேர்); தாகூர் சர் பட்டம் துறப்பு.",
             "ஒத்துழையாமை இயக்கம்: கல்கத்தா காங்கிரஸ் செப் 1920, தொடக்கம் டிசம்பர் 1920; கிலாபத் இயக்க இணைப்பு.",
             "மதுரையில் வேட்டி மட்டும்: 22.9.1921. சௌரி சௌரா: 4.2.1922; இயக்கம் நிறுத்தம் 12.2.1922."]},
          open("tools/story/nm4.json", "w"), ensure_ascii=False, indent=1)
print(n, "shots", sum(len(s["nar"]) for s in out), "chars; thumb", thumb)
d = json.load(open("tools/story/nm4.json"))
for s in d["shorts"]:
    c = sum(len(x["nar"]) for x in d["shots"] if s[0] <= x["n"] <= s[1]); print(s[0], s[1], c, round(c * 0.1116), "s")
