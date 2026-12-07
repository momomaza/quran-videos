# Surah Ta-Ha 20:9–16 — Moses at the fire. Original narration drawing on classical commentary (al-Mizan, Majma' al-Bayan and others).
# Quran English: Ali Quli Qarai, as shown on theoceanofthequran.org/20 (quoted only where exact). Arabic: Tanzil (CC BY 3.0).

A9 = "وَهَلْ أَتَىٰكَ حَدِيثُ مُوسَىٰٓ"
A10a = "إِذْ رَءَا نَارًا فَقَالَ لِأَهْلِهِ ٱمْكُثُوٓا۟ إِنِّىٓ ءَانَسْتُ نَارًا"
A10b = "لَّعَلِّىٓ ءَاتِيكُم مِّنْهَا بِقَبَسٍ أَوْ أَجِدُ عَلَى ٱلنَّارِ هُدًى"
A11 = "فَلَمَّآ أَتَىٰهَا نُودِىَ يَٰمُوسَىٰٓ"
A12 = "إِنِّىٓ أَنَا۠ رَبُّكَ فَٱخْلَعْ نَعْلَيْكَ ۖ إِنَّكَ بِٱلْوَادِ ٱلْمُقَدَّسِ طُوًى"
A12a = "إِنِّىٓ أَنَا۠ رَبُّكَ فَٱخْلَعْ نَعْلَيْكَ"
A12b = "إِنَّكَ بِٱلْوَادِ ٱلْمُقَدَّسِ طُوًى"
A13 = "وَأَنَا ٱخْتَرْتُكَ فَٱسْتَمِعْ لِمَا يُوحَىٰٓ"
A14a = "إِنَّنِىٓ أَنَا ٱللَّهُ لَآ إِلَٰهَ إِلَّآ أَنَا۠"
A14b = "فَٱعْبُدْنِى وَأَقِمِ ٱلصَّلَوٰةَ لِذِكْرِىٓ"
A15 = "إِنَّ ٱلسَّاعَةَ ءَاتِيَةٌ أَكَادُ أُخْفِيهَا"

PH = {"tuwa": "tˈuːwɑː", "madyan": "mˈadjan", "ta-ha": "tˈɑː hˈɑː"}

META = dict(
    verse="20:9-16", badge="TA-HA 20:12",
    thumb_ar="فَٱخْلَعْ نَعْلَيْكَ", thumb_text="“Take off your sandals”",
    title="“Take Off Your Sandals”: Moses at the Fire on the Mountain | Surah Ta-Ha 20:9–16",
)

SLIDES = {
    "open":    dict(type="arabic", ar=A12a, translit="innī ana rabbuka fakhlaʿ naʿlayk",
                    en="“Indeed I am your Lord! So take off your sandals.”"),
    "open2":   dict(type="arabic", ar=A12b, translit="innaka bil-wādil-muqaddasi ṭuwā",
                    en="“You are indeed in the sacred valley of Tuwa.”"),
    "title":   dict(type="title", ar_small=A12, kicker="SURAH TA-HA · VERSES 9–16", title="Take Off Your Sandals",
                    sub="Moses at the fire on the mountain"),
    "p1":      dict(type="section", n="1", title="A Cold Night in the Desert"),
    "night":   dict(type="art", art="photo"),
    "a9":      dict(type="arabic", ar=A9, translit="wa-hal atāka ḥadīthu mūsā", en="“Did the story of Moses come to you…”"),
    "p2":      dict(type="section", n="2", title="A Fire on the Mountain"),
    "fire":    dict(type="art", art="photo"),
    "a10a":    dict(type="arabic", ar=A10a, size=108, translit="idh raʾā nāran fa-qāla li-ahlihi-mkuthū innī ānastu nārā",
                    en="He saw a fire and told his family to wait: “I descry a fire.”"),
    "a10b":    dict(type="arabic", ar=A10b, size=108, translit="laʿallī ātīkum minhā bi-qabasin aw ajidu ʿalan-nāri hudā",
                    en="A brand to bring back… or “some guidance at the fire.”"),
    "path":    dict(type="art", art="photo"),
    "p3":      dict(type="section", n="3", title="“O Moses!”"),
    "bush":    dict(type="art", art="photo"),
    "a11":     dict(type="arabic", ar=A11, translit="fa-lammā atāhā nūdiya yā mūsā", en="“…he was called, ‘O Moses!’”"),
    "p4":      dict(type="section", n="4", title="Take Off Your Sandals"),
    "q12":     dict(type="quote", text="Indeed I am your Lord! So take off your sandals. You are indeed in the sacred valley of Tuwa.", ref="20:12"),
    "sandals": dict(type="art", art="photo"),
    "two":     dict(type="statement", lines=["Bare feet", "on holy ground,", "an empty heart", "before its Lord."]),
    "valley":  dict(type="art", art="photo"),
    "p5":      dict(type="section", n="5", title="“So Listen”"),
    "q13":     dict(type="quote", text="I have chosen you; so listen to what is revealed.", ref="20:13"),
    "p6":      dict(type="section", n="6", title="The First Commands"),
    "a14a":    dict(type="arabic", ar=A14a, translit="innanī ana-llāhu lā ilāha illā ana", en="“Indeed I am Allah—there is no god except Me.”"),
    "a14b":    dict(type="arabic", ar=A14b, translit="faʿbudnī wa-aqimiṣ-ṣalāta li-dhikrī", en="“So worship Me, and maintain the prayer for My remembrance.”"),
    "three":   dict(type="statement", lines=["Know Him.", "Worship Him.", "Pray to remember Him."]),
    "sunrise": dict(type="art", art="photo"),
    "p7":      dict(type="section", n="7", title="The Hour Is Coming"),
    "stars":   dict(type="art", art="photo"),
    "a15":     dict(type="arabic", ar=A15, translit="innas-sāʿata ātiyatun akādu ukhfīhā", en="“Indeed the Hour is bound to come…”"),
    "hearth":  dict(type="art", art="photo"),
    "lesson":  dict(type="statement", lines=["He went looking", "for a little fire.", "He found his Lord."]),
    "close":   dict(type="arabic", ar=A12a, translit="innī ana rabbuka fakhlaʿ naʿlayk",
                    en="“Indeed I am your Lord! So take off your sandals.”"),
    "close2":  dict(type="arabic", ar=A12b, translit="innaka bil-wādil-muqaddasi ṭuwā",
                    en="“You are indeed in the sacred valley of Tuwa.”"),
    "end":     dict(type="end"),
}

LINES = [
    ("open", "Indeed I am your Lord! So take off your sandals.", 0.6),
    ("open2", "You are indeed in the sacred valley of Tuwa.", 1.2),
    ("title", "These words were spoken on a dark mountainside, to a tired traveller who had only gone looking for a little fire. They changed his life, and the history of the world.", 0.5, "G001"),
    ("title", "Today we sit with one of the most moving scenes in the Quran: Moses, alone, in the presence of his Lord.", 1.0, "G002"),

    ("p1", "Part one. A cold night in the desert.", 0.7),
    ("night", "Moses had spent years in exile in Madyan, far from Egypt. Now his term of service was complete, and he set out with his family across the desert.", 0.5, "G002"),
    ("night", "Other passages of the Quran fill in the picture. It was night. It was cold. And it seems they had lost their way.", 0.5, "G058"),
    ("night", "Imagine it. A husband and father, responsible for his family, in the dark, in the cold, with no road in sight.", 0.6, "G007"),
    ("a9", "And the surah opens the story with a question, as if to say: stop, and listen to this. Did the story of Moses come to you?", 1.0),

    ("p2", "Part two. A fire on the mountain.", 0.7),
    ("fire", "Then, far away on the slope of the mountain, he saw it. A fire.", 0.6, "G022"),
    ("a10a", "He told his family: wait here. I descry a fire.", 0.5),
    ("fire", "The word used here means more than simply seeing. It is to perceive something with a sense of comfort and familiarity, the way a lost traveller feels when a light appears in the dark.", 0.5, "G047"),
    ("a10b", "Perhaps, he said, I can bring you back a burning brand to warm you, or find some guidance at the fire. Someone there who can show us the way.", 0.5),
    ("path", "Notice what he hoped for. A little warmth, and directions. That was all.", 0.4, "G056"),
    ("path", "He was looking for someone to guide him along a road. He was about to meet the One who guides every road.", 1.0, "G003"),

    ("p3", "Part three. O Moses!", 0.7),
    ("bush", "When he reached the fire, it was not what he expected. Other verses describe a blessed place, a tree, and a voice calling to him from the side of the valley.", 0.6, "G013"),
    ("a11", "And when he came to it, he was called: O Moses!", 0.8),
    ("bush", "Think about that. In the vastness of the desert, in the middle of the night, he is called by his own name. He is not lost to God. He never was.", 1.0, "G036"),

    ("p4", "Part four. Take off your sandals.", 0.7),
    ("q12", "Indeed I am your Lord! So take off your sandals. You are indeed in the sacred valley of Tuwa.", 0.6, "G013"),
    ("sandals", "Why the sandals? The commentators offer several layers of meaning.", 0.4, "G039"),
    ("sandals", "The first is reverence. This was holy ground, purified and blessed. You do not walk into the presence of a king with the dust of the road on your feet, and this was the presence of the King of kings.", 0.5, "G003"),
    ("sandals", "Some said it was also so that his bare feet might touch the blessed earth of the valley directly, and receive its blessing.", 0.5, "G047"),
    ("two", "And there is a deeper reading. Some narrations understand the sandals as a sign of what the heart carries. Moses had left his family behind in the dark, and his heart was full of worry for them.", 0.5, "G026"),
    ("two", "As if he were being told: here, take off everything you are carrying. Empty your heart of all but Me.", 0.6, "G035"),
    ("valley", "The valley is named: Tuwa. Some commentators connect the name to a word meaning twice, as if this ground had been made holy again and again. And the Quran mentions this sacred valley once more in another surah.", 1.0, "G054"),

    ("p5", "Part five. So listen.", 0.7),
    ("q13", "I have chosen you; so listen to what is revealed.", 0.6, "G013"),
    ("q13", "Before any command, before any mission, the first instruction is simply this: listen. Not with half an ear, but with your whole being.", 0.5, "G051"),
    ("q13", "Moses did not choose himself. He was chosen. And the response to being chosen is not pride. It is attentive humility.", 1.0, "G040"),

    ("p6", "Part six. The first commands.", 0.7),
    ("a14a", "Indeed I am Allah. There is no god except Me.", 0.5),
    ("a14b", "So worship Me, and maintain the prayer for My remembrance.", 0.7),
    ("three", "Look at the order. First, who God is: the One, with no partner. Then, worship Him. Then, prayer.", 0.5, "G054"),
    ("three", "And notice the purpose of prayer given here: for My remembrance. Prayer is not a ritual for its own sake. It is how a forgetful heart is brought back, again and again, to the One it belongs to.", 0.5, "G040"),
    ("sunrise", "Before Moses was sent to Pharaoh, before the staff and the sea, his mission began here: with knowing God, and with prayer.", 1.0, "G003"),

    ("p7", "Part seven. The Hour is coming.", 0.7),
    ("stars", "Then comes a reminder of the end. Indeed the Hour is bound to come. God says He almost keeps it hidden, so that every soul may be repaid for what it strives for.", 0.5, "G013"),
    ("a15", "Indeed the Hour is bound to come.", 0.6),
    ("stars", "Its time is hidden so that we live every day as if it matters. Because it does. And Moses is warned not to let those who follow their desires turn him away from this truth.", 1.0, "G040"),

    ("hearth", "So come back, for a moment, to that cold night. A man, lost, with his family waiting in the dark, walks toward a small fire, hoping for a little warmth and a little direction.", 0.5, "G007"),
    ("hearth", "And he finds far more than he asked for. He finds his Lord, who knew his name all along.", 0.5, "G036"),
    ("lesson", "Sometimes we go looking for small things: a way out, a little comfort, an answer. And Allah, in His generosity, gives us Himself.", 0.6, "G003"),
    ("lesson", "So when you stand to pray, take off what you are carrying. You are standing on holy ground.", 1.0, "G040"),
    ("close", "Indeed I am your Lord! So take off your sandals.", 0.6),
    ("close2", "You are indeed in the sacred valley of Tuwa.", 1.6),
    ("end", "Thank you for watching. Join us for one verse a day, God willing.", 3.0, "G029"),
]

IMAGES = {
    "night":   "Vast desert at night under a deep starry sky, a small camp of dark goat-hair tents and resting camels in the distance, cold wind lifting sand, blue moonlight, rugged Sinai mountains on the horizon, no people, cinematic wide shot, film still, realistic",
    "fire":    "A small warm fire glowing high on the slope of a dark rocky granite mountain at night, seen from far below across a cold desert valley, faint mist, stars overhead, sense of mystery and hope, no people, cinematic, film still, realistic",
    "path":    "A narrow rocky path winding up a dark mountainside at night toward a soft golden glow near the top, stars, cool blue shadows and warm distant light, no people, cinematic, film still, realistic",
    "bush":    "A lone desert bush on a rocky mountainside at night enveloped in a soft brilliant golden-white radiance like fire that does not consume it, gentle sparks of light rising into the dark, reverent awe-inspiring holy atmosphere, no people, no figures, cinematic, film still",
    "sandals": "A pair of simple ancient leather sandals resting on smooth stones of a sacred mountain valley at first light, soft golden glow, shallow depth of field, peaceful and reverent, no people, no feet, cinematic, film still, realistic",
    "valley":  "A quiet sacred valley between towering red granite mountains at dawn, first light spilling over the peaks, gentle mist on the valley floor, serene holy atmosphere, no people, cinematic wide shot, film still, realistic",
    "sunrise": "Sunrise over the rugged peaks of the Sinai mountains, golden rays spreading across layered ridges and desert below, majestic and hopeful, no people, cinematic wide shot, film still, realistic",
    "stars":   "The Milky Way arching over dark silent desert mountains, countless stars, a deep sense of eternity and awe, no people, cinematic wide shot, long exposure, realistic",
    "hearth":  "Close-up of glowing embers and small flames of a campfire on desert sand at night, warm light against deep darkness, a few sparks rising, intimate and calm, no people, cinematic, shallow depth of field, realistic",
}
