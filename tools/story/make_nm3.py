# Builds tools/story/nm3.json: Indian National Movement series, part 3 - Congress, Swadeshi and V.O. Chidambaram Pillai (approved 2026-12-01, "Script ok").
# Facts checked 2026-12-01: GKToday "Foundation of INC" (28.12.1885 Bombay, Gokuldas Tejpal Sanskrit College, 72 delegates, Bonnerjee, Poona->Bombay because of cholera, Hume one of the coordinators);
# GKToday "Partition of Bengal and Nationalist Response" (order July 1905 by Curzon, effective 16.10.1905, Tagore rakhi, boycott of cloth, sugar, salt, annulled at Delhi Durbar Dec 1911);
# Wikipedia Surat Split (1907, shoes and chairs thrown, police stopped meeting, Tilak 6 years Mandalay, reunited Lucknow 1916);
# Wikipedia Swadeshi Steam Navigation Co. (registered 1906, Rs 10 lakh, 40,000 shares, Pandithurai Thevar sold Pambur village for Rs 1.5 lakh shares, Haji Mohammed Rowther Sait Rs 2 lakh,
# SS Gallia from France with help of Tilak and Aurobindo, 1,300 passengers, flag 'Vande Mataram', SS Lavo, Tuticorin-Colombo, fares Re 1 vs 50 paise, free umbrellas, liquidated 1911, one ship sold to rival);
# Wikipedia V.O. Chidambaram Pillai (arrest 12.3.1908 with Subramanya Siva, two life terms ~40 years, first political strike at Thoothukudi, 4 killed in Tirunelveli, Coimbatore jail oil press, released 12.12.1912).
# Bengal population figure left out (source numbers disagree). Hume described only as 'one of the coordinators'.
import json
C = {
 "DEL": "about seventy Indian delegates in turbans and long coats, a few in western suits, seated in rows inside a grand 1885 Bombay college hall, gas lamps glowing",
 "HUM": "a tall elderly Englishman with a white beard in a dark Victorian suit, standing at the front of a hall, calm and thoughtful",
 "NAO": "Dadabhai Naoroji, an elderly Indian man with a long white beard, white turban and long black coat, at a desk with ledgers and charts of figures",
 "CUR": "a stern British Viceroy in a formal uniform with a sash, bending over a large map of Bengal with a red pen, in a grand office",
 "VOC": "V. O. Chidambaram Pillai, a determined young Tamil lawyer with a thick moustache, white turban, white dhoti and black lawyer's coat, in 1906 Tuticorin",
 "SHIP": "a grey steamship with a tall black funnel and a flag bearing the words Vande Mataram, sailing on a blue sea at the harbour of Tuticorin",
 "HARB": "the Tuticorin harbour of 1906 with cargo boats, dock workers carrying sacks and a steamship at the quay, warm morning light",
}
G = [
("curious and quick, the hook",
 [("1857 புரட்சி தோத்துச்சு. 1858-ல இந்தியா ராணியின் நேரடி ஆட்சிக்குள்ள போச்சு. இனி துப்பாக்கியால முடியாதுன்னு படிச்சவங்க புரிஞ்சுகிட்டாங்க.", "A dusty rifle abandoned on a stone floor, a small group of educated Indians in the background looking at it thoughtfully, grey evening light.", "துப்பாக்கி தோற்றது", ""),
  ("அவங்க ஆயுதம் மாறுச்சு. மனு, கூட்டம், பேச்சு.", "Indian men in coats writing petitions with quill pens at a long table, lamps glowing, a stack of papers.", "புது ஆயுதம்: பேச்சு", "")]),
("calm, the birth of Congress",
 [("1885 டிசம்பர் 28. பம்பாய்ல கோகுல்தாஸ் தேஜ்பால் சமஸ்கிருதக் கல்லூரியில 72 பேர் கூடினாங்க. அதுதான் இந்திய தேசிய காங்கிரஸ். முதல் தலைவர் வோமேஷ் சந்திர பானர்ஜி.", "{DEL}", "காங்கிரஸ், 1885", ""),
  ("இதை ஒருங்கிணைச்சவங்களில ஒருத்தர், ஏ.ஓ. ஹியூம் என்ற ஆங்கிலேயர்.", "{HUM}, with Indian delegates around him, a banner in the background.", "ஏ.ஓ. ஹியூம்", ""),
  ("சுவாரசியம் என்னன்னா, கூட்டம் முதல்ல புனேவுல நடக்க இருந்தது. காலரா பரவுனதால பம்பாய்க்கு மாத்துனாங்க.", "A Poona street with a cholera warning notice on a wall, a horse carriage turning away, dusk.", "காலரா! இடம் மாற்றம்", "")]),
("steady, the polite beginning",
 [("ஆரம்ப காங்கிரஸ் பணிவா கோரிக்கை வைச்சுச்சு. ஆனா தாதாபாய் நௌரோஜி கணக்கோட நிரூபிச்சார்.", "{NAO}", "தாதாபாய் நௌரோஜி", ""),
  ("இந்தியாவோட செல்வம் பிரிட்டனுக்கு ஓடுது. அதுதான் செல்வ வடிகால்.", "Golden coins flowing in a long stream from an Indian village into the hold of a British ship, dramatic light.", "செல்வ வடிகால்", "")]),
("tense, the Bengal partition",
 [("1905 ஜூலை. வைஸ்ராய் கர்சன் வங்காளத்தைப் பிரிக்க உத்தரவு போட்டார். அக்டோபர் 16 முதல் அமல்.", "{CUR}", "வங்காளப் பிரிவினை", ""),
  ("மக்கள் அன்னைக்கு துக்க நாள் கடைப்பிடிச்சாங்க. தாகூர் ராக்கி கட்டி இந்து முஸ்லிம் ஒற்றுமையைக் காட்டச் சொன்னார். வெளிநாட்டுத் துணி, சர்க்கரை, உப்பு எல்லாம் புறக்கணிப்பு.", "Hindu and Muslim neighbours tying rakhi threads on each other's wrists in a Bengal street, a bonfire of foreign cloth behind them.", "ராக்கி, புறக்கணிப்பு", ""),
  ("இதுதான் சுதேசி இயக்கம். ஆறே வருஷத்துல அரசு பணிஞ்சது. 1911 டெல்லி தர்பாருல பிரிவினை ரத்து.", "A grand durbar in Delhi, a royal announcement being read aloud, a cheering crowd, golden light.", "1911: ரத்து!", "")]),
("dramatic, the Surat split",
 [("ஆனா காங்கிரஸுக்குள்ளயே புயல். 1907 சூரத் மாநாட்டுல பணிவு வழி ஆதரவாளர்களும், திலகர் தலைமையிலான தீவிரவாதிகளும் மோதிக்கிட்டாங்க.", "A chaotic Congress pandal in Surat, leaders on a platform shouting at each other, audience on their feet.", "சூரத் மோதல், 1907", ""),
  ("செருப்பு பறந்துச்சு. நாற்காலிகள் வீசப்பட்டுச்சு. போலீஸ் வந்து கூட்டத்தையே நிறுத்துச்சு.", "A flying shoe and wooden chairs in the air over a panicking crowd inside a large tent, police running in.", "செருப்பு, நாற்காலிகள்!", ""),
  ("காங்கிரஸ் ரெண்டா உடைஞ்சது. 1916 லக்னோவுலதான் மறுபடி சேர்ந்தது. திலகருக்கு மாண்டலே சிறையில 6 வருஷம்.", "Bal Gangadhar Tilak, a stern Indian man with a white turban and a moustache, behind iron bars in a distant prison cell, sad grey light.", "திலகர், மாண்டலே", "")]),
("warm and proud, the Tamil story",
 [("இப்போ தமிழ்நாடு. தூத்துக்குடி வழக்கறிஞர் வ.உ. சிதம்பரம் பிள்ளை ஒரு பெரிய கனவு கண்டார். கடலில ஆங்கிலேயருக்கே போட்டி!", "{VOC}, looking at the sea from the harbour wall, a big dream in his eyes.", "வ.உ. சிதம்பரம் பிள்ளை", ""),
  ("1906-ல சுதேசி நீராவிக் கப்பல் கம்பெனி பதிவானது. மூலதனம் 10 லட்சம் ரூபாய். 40,000 பங்குகள்.", "A handwritten share certificate with a ship drawn on it, rupee coins and ink pen on a wooden desk, warm light.", "10 லட்சம் மூலதனம்", ""),
  ("பணம் எப்படி வந்தது? பாலவனத்தம் ஜமீன்தார் பாண்டித்துரை தேவர் பாம்பூர் கிராமத்தையே வித்து, ஒன்றரை லட்சத்துக்கு பங்கு வாங்கினார்.", "A Tamil zamindar in a rich turban handing a village land deed to a lawyer, a village with coconut trees visible through a window.", "கிராமத்தையே விற்றார்!", ""),
  ("ஹாஜி முகமது ரௌதர் சேட் 2 லட்சம். இந்துவும் முஸ்லிமும் சேர்ந்து கட்டுன கம்பெனி.", "A Hindu merchant and a Muslim merchant shaking hands over a table of ledgers, an open window with ships in the sea.", "இந்து, முஸ்லிம் ஒற்றுமை", "")]),
("exciting, the ships",
 [("முதல் கப்பல் எஸ்.எஸ். காலியா. பிரான்ஸ்ல இருந்து வாங்குனது, திலகர் மற்றும் அரவிந்தர் உதவியோட. 1,300 பயணிகள் ஏறலாம். கொடியில வந்தே மாதரம்!", "{SHIP}, arriving at the quay with a cheering crowd on the shore.", "எஸ்.எஸ். காலியா", ""),
  ("இரண்டாவது கப்பல் எஸ்.எஸ். லாவோ. வழித்தடம், தூத்துக்குடியிலிருந்து கொழும்பு.", "{HARB}, a second steamship leaving for Colombo, with crowds waving.", "தூத்துக்குடி - கொழும்பு", "")]),
("playful then tense, the fare war",
 [("ஆங்கிலேய கம்பெனி பயந்துச்சு. பயணக் கட்டணத்தை 1 ரூபாய்க்குக் குறைச்சாங்க. வ.உ.சி. 50 பைசாவுக்குக் குறைச்சார்.", "Two ticket counters side by side at a harbour, one with a board saying one rupee and the other fifty paise, a queue of villagers.", "1 ரூபாய் vs 50 பைசா", ""),
  ("அவங்க இலவசக் குடை கொடுத்தாங்க! ஆனாலும் மக்கள் சுதேசி கப்பலையே தேடிப் போனாங்க.", "A British officer handing out free umbrellas, villagers walking past him towards the Indian steamship, amused faces.", "இலவசக் குடை!", "")]),
("serious and sad, the arrest",
 [("அரசு வேற வழி தேடுச்சு. 1908 மார்ச் 12. வ.உ.சி.யும் சுப்பிரமணிய சிவாவும் கைது.", "{VOC}, in handcuffs between two policemen at dawn, a dignified look on his face, Subramanya Siva beside him.", "கைது, 1908", ""),
  ("தண்டனை இரட்டை ஆயுள், சுமார் 40 வருஷம்.", "A judge in a wig reading a verdict in a court, a stern face, a heavy wooden gavel on the table.", "40 ஆண்டு தண்டனை", ""),
  ("தூத்துக்குடில வேலைநிறுத்தம். அதை இந்தியாவோட முதல் அரசியல் வேலைநிறுத்தம்னு சொல்வாங்க. திருநெல்வேலில கலவரம், போலீஸ் சூட்டுல 4 பேர் இறந்தாங்க.", "A silent crowd of port workers sitting on the ground in front of closed shops, a lone police line in the street, smoke in the distance.", "முதல் அரசியல் வேலைநிறுத்தம்", "")]),
("quiet and moving, the jail",
 [("கோயம்புத்தூர் சிறையில வழக்கறிஞரான அவரை மாடு போல செக்குல பூட்டி இழுக்க வச்சாங்க.", "{VOC}, thin and tired, pulling a heavy wooden oil press in a prison yard like an ox, guards watching, harsh sunlight.", "செக்கிழுத்த செம்மல்", ""),
  ("1912 டிசம்பர் 12 விடுதலை. ஆனா அதுக்குள்ள கம்பெனி 1911-ல மூடிடுச்சு, ஒரு கப்பலை போட்டி நிறுவனத்துக்கே வித்துட்டாங்க.", "{VOC}, older and frail, standing at the Tuticorin harbour looking at an empty quay where his ships once stood, evening light.", "1912: விடுதலை", ""),
  ("இருந்தாலும், இந்தியர் கடலில கப்பல் ஓட்டலாம்னு நிரூபிச்சது அவர்தான். அதனாலதான் அவர் கப்பலோட்டிய தமிழன்.", "{VOC}, standing proudly at the ship's bow with the sea wind, golden sunrise behind him.", "கப்பலோட்டிய தமிழன்", "")]),
("hopeful, the bridge",
 [("அதே நேரம் தென் ஆப்பிரிக்காவுல ஒரு வழக்கறிஞர் புது ஆயுதத்தை சோதிச்சிட்டிருந்தார். துப்பாக்கி இல்ல, சத்தியாகிரகம். அவர் பேர் மோகன்தாஸ் காந்தி.", "A thin Indian lawyer in a western coat and turban standing calmly in front of a South African street crowd, holding no weapon, early morning light.", "தென் ஆப்பிரிக்காவில்", ""),
  ("அவர் இந்தியா வந்தா என்ன ஆகும்? அடுத்த பகுதியில.", "A ship on the ocean heading towards the Indian coast at sunrise, a lone figure on the deck looking ahead.", "அடுத்த பகுதி", "")]),
("calm, the close",
 [("தேர்வுக்கு நினைவு வச்சுக்கோங்க. காங்கிரஸ், 28 டிசம்பர் 1885, பம்பாய். வங்காளப் பிரிவினை, 16 அக்டோபர் 1905. சூரத் பிளவு, 1907. வ.உ.சி. கைது, 12 மார்ச் 1908. சேனலை சப்ஸ்கிரைப் பண்ணுங்க.", "A glowing chalk-style notice with five short golden tags beside a steamship and a lit lamp, warm light.", "தேர்வு குறிப்பு", "")]),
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
thumb = [first("இப்போ தமிழ்நாடு"), first("முதல் கப்பல்"), first("கோயம்புத்தூர்")]
json.dump({"title": "துப்பாக்கி தோற்றது, கப்பல் புறப்பட்டது! – தேசிய இயக்கம் பகுதி 3", "shots": out, "scenes": scenes, "anims": {}, "thumb": thumb,
           "shorts": [[first("முதல் கப்பல்"), first("அவங்க இலவசக்"), "கிராமத்தையே விற்று கப்பல்!", "வ.உ.சி. கப்பல் கம்பெனி"],
                      [first("ஆனா காங்கிரஸுக்குள்ளயே"), first("காங்கிரஸ் ரெண்டா"), "செருப்பு பறந்த காங்கிரஸ்!", "சூரத் பிளவு 1907"],
                      [first("தூத்துக்குடில வேலைநிறுத்தம்"), first("இருந்தாலும், இந்தியர்"), "செக்கிழுத்த செம்மல்!", "வ.உ. சிதம்பரம் பிள்ளை"]],
           "exam_cards": [
             "இந்திய தேசிய காங்கிரஸ்: 28.12.1885, பம்பாய் (கோகுல்தாஸ் தேஜ்பால் கல்லூரி); 72 பிரதிநிதிகள்; முதல் தலைவர் வோமேஷ் சந்திர பானர்ஜி.",
             "வங்காளப் பிரிவினை: கர்சன், அமல் 16.10.1905; சுதேசி இயக்கம்; ரத்து: 1911 டெல்லி தர்பார்.",
             "சூரத் பிளவு: 1907; மிதவாதிகள் vs தீவிரவாதிகள் (திலகர்); மீண்டும் இணைவு: லக்னோ 1916.",
             "சுதேசி நீராவிக் கப்பல் கம்பெனி: 1906, வ.உ.சி.; கப்பல்கள் காலியா, லாவோ; தூத்துக்குடி - கொழும்பு; மூடல் 1911.",
             "வ.உ.சி. கைது: 12.3.1908 (சுப்பிரமணிய சிவாவுடன்); இரட்டை ஆயுள்; கோவை சிறையில் செக்கிழுப்பு; விடுதலை 12.12.1912."]},
          open("tools/story/nm3.json", "w"), ensure_ascii=False, indent=1)
print(n, "shots", sum(len(s["nar"]) for s in out), "chars; thumb", thumb)
