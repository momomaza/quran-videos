# Verse 1:2 — narration adapted (original wording) from the Exposition of The Ocean of the Quran (EQTP), theoceanofthequran.org/1-2
# Quran quotations: Ali Quli Qarai translation as presented on that page.

VERSE_AR = "ٱلْحَمْدُ لِلَّهِ رَبِّ ٱلْعَٰلَمِينَ"

META = dict(
    verse="1:2", badge="VERSE 2",
    thumb_ar=VERSE_AR, thumb_text="What “Alhamdulillah” really means",
    next_label="VERSE 3", next_ar="ٱلرَّحْمَٰنِ ٱلرَّحِيمِ", next_en="The All-beneficent, the All-merciful",
    title="Alhamdulillah: What It Really Means to Praise Allah | Surah al-Fatihah, Verse 2",
)

SLIDES = {
    "open":    dict(type="arabic", ar=VERSE_AR, translit="al-ḥamdu lillāhi rabbi l-ʿālamīn",
                    en="All praise belongs to Allah, the Lord of all nations."),
    "title":   dict(type="title", ar_small=VERSE_AR, kicker="SURAH AL-FĀTIḤAH · VERSE 2", title="All Praise Belongs to Allah",
                    sub="Why praise comes right after His name"),
    "p1":      dict(type="section", n="1", title="Three Truths in One Sentence"),
    "three":   dict(type="statement", lines=["He is the Lord.", "We are His servants.", "Every blessing is from Him."]),
    "p2":      dict(type="section", n="2", title="A Lord Who Needs Nothing"),
    "cosmos":  dict(type="art", art="cosmos"),
    "selfless":dict(type="statement", lines=["Allah nurtures us", "for our good alone.", "He gains nothing from us."]),
    "p3":      dict(type="section", n="3", title="Counting the Blessings"),
    "q1434":   dict(type="quote", text="If you enumerate Allah's blessings, you will not be able to count them.", ref="14:34 · 16:18"),
    "rain":    dict(type="art", art="rain"),
    "q4228":   dict(type="quote", text="It is He who sends down the rain after they have been despondent, and unfolds His mercy…", ref="42:28"),
    "lamp":    dict(type="art", art="lamp"),
    "never":   dict(type="statement", lines=["We can never fully praise Him,", "because we can never", "fully count His gifts."]),
    "p4":      dict(type="section", n="4", title="Lord of All Nations"),
    "exist":   dict(type="art", art="tree"),
    "alamin":  dict(type="arabic", ar="رَبِّ ٱلْعَٰلَمِينَ", translit="rabbi l-ʿālamīn", en="Lord of all nations · Lord of all the worlds"),
    "q4536":   dict(type="quote", text="So all praise belongs to Allah, the Lord of the heavens and the Lord of the earth, the Lord of all nations.", ref="45:36"),
    "q7156":   dict(type="quote", text="My mercy embraces all things.", ref="7:156"),
    "p5":      dict(type="section", n="5", title="How to Truly Praise"),
    "conds":   dict(type="statement", lines=["Know that He is the Giver.", "Be content with what He gives.", "Never use His gifts to disobey Him."]),
    "q2180":   dict(type="quote", text="Will you then be grateful?", ref="21:80"),
    "p6":      dict(type="section", n="6", title="When Blessings Become Veils"),
    "path":    dict(type="art", art="path"),
    "p7":      dict(type="section", n="7", title="Thanking People"),
    "dates":   dict(type="art", art="dates"),
    "through": dict(type="statement", lines=["Every good thing", "comes from Allah,", "sometimes through", "the hands of others."]),
    "dawn":    dict(type="art", art="dawn"),
    "close":   dict(type="arabic", ar=VERSE_AR, translit="al-ḥamdu lillāhi rabbi l-ʿālamīn",
                    en="All praise belongs to Allah, the Lord of all nations."),
    "end":     dict(type="end"),
}

LINES = [
    ("open", "All praise belongs to Allah, the Lord of all nations.", 1.0),
    ("title", "In the first verse, we began in the name of Allah. In the second, we praise Him.", 0.4),
    ("title", "This is how Allah teaches us to begin: with His name and His remembrance, and then with His praise.", 0.9),

    ("p1", "Part one. Three truths in one sentence.", 0.6),
    ("three", "This short verse affirms three things at once.", 0.3),
    ("three", "That Allah is the Lord. That we are His servants. And that every blessing we enjoy comes from Him.", 0.4),
    ("three", "And the verses that follow give two more reasons to praise Him: His mercy, and His mastery of the Day of Judgement.", 0.9),

    ("p2", "Part two. A Lord who needs nothing.", 0.6),
    ("cosmos", "Rabb, Lord, is the One who owns something, cares for it, and raises it, step by step, toward its perfection.", 0.4),
    ("cosmos", "Human care is never completely selfless. Even a loving parent gains something in return: joy, companionship, or hope for the future.", 0.4),
    ("selfless", "But Allah nurtures His creation for its own good alone. He gains nothing from us, and He loses nothing without us.", 0.9),

    ("p3", "Part three. Counting the blessings.", 0.6),
    ("q1434", "Try to count what you have been given, and you will soon see why the Quran says: if you enumerate Allah's blessings, you will not be able to count them.", 0.5),
    ("q1434", "Start with your own body. Your eyes, your heartbeat, the breath you just took without even thinking.", 0.5),
    ("rain", "Then look outside yourself. The rain, the food it brings out of the earth, the people who love you.", 0.4),
    ("q4228", "It is He who sends down the rain after they have been despondent, and unfolds His mercy.", 0.6),
    ("lamp", "Then the blessings of the mind and of faith, the light that guides you back to Him.", 0.4),
    ("lamp", "And then the harms He turned away from you, which you never even knew were coming.", 0.5),
    ("never", "This is why we can never praise Him as He deserves. We cannot even count what He has given.", 0.9),

    ("p4", "Part four. Lord of all nations.", 0.6),
    ("exist", "The very first blessing of all is existence itself. Nothing in creation brought itself into being.", 0.4),
    ("exist", "Every tree, every creature, every person, owes the simple fact that it exists to Allah.", 0.4),
    ("alamin", "That is why the verse calls Him the Lord of all nations. All peoples, all worlds, all living things.", 0.5),
    ("q4536", "So all praise belongs to Allah, the Lord of the heavens and the Lord of the earth, the Lord of all nations.", 0.5),
    ("q7156", "And His care reaches every one of them. My mercy embraces all things.", 0.9),

    ("p5", "Part five. How to truly praise.", 0.6),
    ("conds", "One of the early scholars, Shaqiq ibn Ibrahim, said that true praise has three conditions.", 0.4),
    ("conds", "First, know that Allah is the One who gave you every blessing. Second, be pleased and content with what He has given.", 0.4),
    ("conds", "And third, never use His blessings to disobey Him.", 0.5),
    ("q2180", "Praise is not only a word on the tongue. It is a way of living with what we have been given. Will you then be grateful?", 0.9),

    ("p6", "Part six. When blessings become veils.", 0.6),
    ("path", "Every blessing is like a sign on the road, pointing toward the One who gave it.", 0.4),
    ("path", "But if we stop at the sign, and fall in love with it, and forget where it was pointing, the blessing becomes a veil between us and Allah.", 0.4),
    ("path", "Praise keeps the sign in its place. It turns our eyes from the gift back to the Giver.", 0.9),

    ("p7", "Part seven. Thanking people.", 0.6),
    ("dates", "What about the people who help us? Should we not thank them too?", 0.4),
    ("dates", "Of course we should. But a believer thanks them as the means through which Allah's blessing arrived, never as an independent source of good.", 0.4),
    ("through", "Every good thing comes from Allah, even when it reaches us through the hands of others.", 0.9),

    ("dawn", "So when you say Alhamdulillah, you are not only saying thank you.", 0.4),
    ("dawn", "You are saying: every good thing I have ever received, from my first breath until this very moment, came from Allah.", 0.6),
    ("close", "All praise belongs to Allah, the Lord of all nations.", 1.4),
    ("end", "Next time, God willing: verse three.", 3.0),
]
