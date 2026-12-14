# The Story of Yusuf, Part 2: Sold for a Few Coins (Quran 12:19-22)
# Narration adapted (original wording) from the Exposition of verses 12:19-22 in The Ocean of the Quran (EQTP),
# theoceanofthequran.org. Quran quotations: Ali Quli Qarai, only the wording available in the saved notes;
# anything beyond that is narrated as a paraphrase and never shown in quotation marks.
# Visuals: AI-generated illustrative imagery (Higgsfield). No people, prophets or faces are depicted.
# *word* = gold highlight in captions (asterisks are removed before speech).

AR19 = "وَجَآءَتْ سَيَّارَةٌ فَأَرْسَلُوا۟ وَارِدَهُمْ فَأَدْلَىٰ دَلْوَهُۥ ۖ قَالَ يَٰبُشْرَىٰ هَٰذَا غُلَٰمٌ"
AR20 = "وَشَرَوْهُ بِثَمَنٍۭ بَخْسٍ دَرَٰهِمَ مَعْدُودَةٍ وَكَانُوا۟ فِيهِ مِنَ ٱلزَّٰهِدِينَ"
AR21 = "وَقَالَ ٱلَّذِى ٱشْتَرَىٰهُ مِن مِّصْرَ لِٱمْرَأَتِهِۦٓ أَكْرِمِى مَثْوَىٰهُ"
AR22 = "وَلَمَّا بَلَغَ أَشُدَّهُۥٓ ءَاتَيْنَٰهُ حُكْمًا وَعِلْمًا ۚ وَكَذَٰلِكَ نَجْزِى ٱلْمُحْسِنِينَ"

EN19 = "And there came a caravan, and they sent their water-drawer, who let down his bucket. ‘Good news!’ he said. […]"
EN20 = "And they sold him for a cheap price, a few dirhams, and they were uninterested in him."
EN21 = "The man from Egypt who had bought him said to his wife: ‘Give him an honourable place [in the household]. […]’"
EN22 = "When he came of age, We gave him judgement and [sacred] knowledge, and thus do We reward the virtuous."

META = dict(
    title="Sold for a Few Coins: How Yusuf Went From a Well to Egypt | The Story of Yusuf, Part 2",
    short_label="THE STORY OF YUSUF · PART 2",
    thumb_text="SOLD FOR A FEW COINS",
    thumb_bg="coins",
    next_text="Next: Part 3 — Yusuf's greatest test, and the refuge he sought in God",
)

# Each scene: bg image key, camera move, optional overlay, narration lines (text, pause after).
SCENES = [
    dict(bg="well_night", move="in", ov=dict(t="hook", text="Pulled from a well.\nSold for a few coins."), lines=[
        ("A boy is pulled out of a well by strangers.", 0.4),
        ("Soon after, he is sold for a handful of silver coins.", 0.5),
        ("And yet the Quran tells us that this was exactly how God was *establishing* him.", 0.9)]),
    dict(bg="desert_dawn", move="out", ov=dict(t="title", kicker="THE STORY OF YUSUF · PART 2", title="Sold for a Few Coins", sub="Surah Yusuf · verses 19–22"), lines=[
        ("This is the story of Prophet Yusuf, peace be upon him, and four verses that carry him from the bottom of a well to a house in Egypt.", 0.4),
        ("We'll take it one verse at a time, and at the end, three lessons this part of the story leaves us with.", 0.9)]),
    dict(bg="shirt", move="left", lines=[
        ("First, where we left off.", 0.3),
        ("Yusuf's brothers, jealous of their father's love for him, threw him into a well.", 0.3),
        ("They came home at night with his shirt stained in false blood, and said a wolf had eaten him.", 0.3),
        ("Their father, Jacob, did not believe them. He chose *beautiful patience*, and turned to God for help.", 0.9)]),

    dict(bg="caravan", move="right", ov=dict(t="chapter", n="1", title="A Bucket in the Dark"), lines=[
        ("Part one. A bucket in the dark.", 0.6)]),
    dict(bg="caravan", move="in", lines=[
        ("Out on the trade route, a caravan is passing, just as one of the brothers had said one would.", 0.3),
        ("A caravan sends one man ahead to find water. The Arabic calls him the *wārid*: the water-drawer.", 0.6)]),
    dict(bg="bucket", move="up", ov=dict(t="verse", ar=AR19, en=EN19, ref="Quran 12:19"), lines=[
        ("And there came a caravan, and they sent their water-drawer, who let down his bucket. Good news, he said.", 1.0)]),
    dict(bg="bucket", move="in", lines=[
        ("The commentator Tabrisi records that Yusuf took hold of the rope, and was pulled up into the light.", 0.3),
        ("And the first words spoken over him were a shout of joy. *Good news!*", 0.4),
        ("But listen to what that joy was about. It was not the joy of saving a child. It was the joy of finding something to *sell*.", 0.8)]),
    dict(bg="desert_dawn", move="right", ov=dict(t="card", lines=["“Good news!” at the well.", "Grief in his father's home.", "One boy. Two hearts."]), lines=[
        ("Hold that cry next to another one. Far away, a father is grieving the son he believes is lost.", 0.3),
        ("One boy, seen by two hearts. One sees *merchandise*. The other sees a *beloved son*.", 0.9)]),
    dict(bg="market", move="left", lines=[
        ("The verse goes on to say that they hid him away as goods for trade, and that Allah knew well what they were doing.", 0.4),
        ("The word is *biḍāʿah*: goods set aside to be sold.", 0.3),
        ("Yusuf most likely told them who he was. They chose profit over rescue, and kept him hidden, perhaps so that no one else in the caravan could claim a share.", 0.8)]),
    dict(bg="stars", move="up", lines=[
        ("But notice how the verse ends. *Allah knew* what they were doing.", 0.4),
        ("A plot can be hidden from a whole caravan. It cannot be hidden from God.", 0.3),
        ("Yusuf was lost to his family. He was never lost to his *Lord*.", 1.0)]),

    dict(bg="coins", move="in", ov=dict(t="chapter", n="2", title="A Few Silver Coins"), lines=[
        ("Part two. A few silver coins.", 0.6)]),
    dict(bg="coins", move="out", ov=dict(t="verse", ar=AR20, en=EN20, ref="Quran 12:20"), lines=[
        ("And they sold him for a cheap price, a few dirhams, and they were uninterested in him.", 1.0)]),
    dict(bg="coins", move="left", lines=[
        ("Almost every word here lowers his price. *Bakhs* means short of its real value.", 0.3),
        ("Dirhams are silver coins, and this is the only place in the Quran where the word appears.", 0.3),
        ("And the coins were *counted*. The commentator Zamakhshari explains that large sums were weighed. Small sums were simply counted. Counted means: only a *few*.", 0.8)]),
    dict(bg="road", move="right", lines=[
        ("Why so cheap? One explanation: a boy with no known family raised questions, and a quick, cheap sale avoided them.", 0.3),
        ("And the sellers were *zāhidīn*: indifferent. They placed no value on him at all.", 0.8)]),
    dict(bg="road", move="in", ov=dict(t="card", lines=["Sold for a handful of coins.", "Trusted, one day,", "with the storehouses of Egypt."]), lines=[
        ("Here is the irony. The boy they sold for a handful of coins would one day be trusted with the *storehouses* of Egypt.", 0.4),
        ("And there is a warning in it for us. How often do we trade something priceless, our faith, our hereafter, for a little of this world?", 0.3),
        ("It is like swapping a *diamond* for a mule.", 0.9)]),
    dict(bg="lamp", move="out", lines=[
        ("There is one more detail the commentators record.", 0.3),
        ("Reports cited by Suyuti from Imam Ali, and by Qurtubi from al-Hasan, teach that a foundling child is *free*, never a slave.", 0.4),
        ("By that teaching, a foundling like Yusuf could never rightfully be sold. He was sold, but he was never truly theirs.", 1.0)]),

    dict(bg="nile", move="in", ov=dict(t="chapter", n="3", title="A New Home in Egypt"), lines=[
        ("Part three. A new home in Egypt.", 0.6)]),
    dict(bg="nile", move="right", lines=[
        ("The caravan reaches Egypt, and Yusuf is bought by a man of high rank. Later in the surah he is called *al-ʿAzīz*, a title of power.", 0.8)]),
    dict(bg="courtyard", move="in", ov=dict(t="verse", ar=AR21, en=EN21, ref="Quran 12:21"), lines=[
        ("The man from Egypt who had bought him said to his wife: Give him an honourable place in the household.", 1.0)]),
    dict(bg="courtyard", move="left", lines=[
        ("He saw something in this boy. He hoped Yusuf might be useful to them, or that they might even *adopt him as a son*.", 0.3),
        ("Those words echo another scene in the Quran, when the wife of Pharaoh found the infant Moses and hoped for the very same thing.", 0.8)]),
    dict(bg="courtyard", move="out", ov=dict(t="card", lines=["Thrown away by his brothers.", "Honoured by strangers."]), lines=[
        ("Thrown away by his own brothers. Honoured by strangers. This is how the first act of the story ends.", 0.9)]),
    dict(bg="lamp", move="in", lines=[
        ("Then the verse steps back, and tells us what was really happening.", 0.3),
        ("God says that this is how He *established* Yusuf in the land, so that He could teach him the interpretation of events.", 0.3),
        ("Some commentators explain that this means not only the meaning of dreams, but wisdom about events themselves: how things unfold, and why.", 0.8)]),
    dict(bg="stars", move="out", lines=[
        ("And the verse closes by saying that Allah prevails over His affairs, but most people do not know.", 0.4),
        ("The brothers had a plan. The traders had a plan. Every one of those plans became a step in *God's plan*.", 1.0)]),

    dict(bg="lamp", move="right", ov=dict(t="chapter", n="4", title="Wisdom and Knowledge"), lines=[
        ("Part four. Wisdom and knowledge.", 0.6)]),
    dict(bg="lamp", move="in", ov=dict(t="verse", ar=AR22, en=EN22, ref="Quran 12:22"), lines=[
        ("When he came of age, We gave him judgement and sacred knowledge, and thus do We reward the virtuous.", 1.0)]),
    dict(bg="nile", move="left", lines=[
        ("*Ashudd* means full maturity: the point when a person's strength is firmly bound together.", 0.3),
        ("When exactly is that? Commentators have given about nine different answers, from puberty to the age of forty.", 0.8)]),
    dict(bg="lamp", move="out", ov=dict(t="card", lines=["Ḥukm · judgement and wisdom", "ʿIlm · sacred knowledge"]), lines=[
        ("And what was he given? *Ḥukm*, judgement, and *ʿilm*, knowledge.", 0.3),
        ("Many commentators say that ḥukm here means prophethood.", 0.3),
        ("Others read it differently, as wisdom: a true grasp of divine realities, drawing on Allamah Tabatabai, because another verse mentions judgement and prophethood separately.", 0.8)]),
    dict(bg="wheat", move="up", lines=[
        ("And thus do We reward the virtuous. These gifts did not come to Yusuf by chance.", 0.3),
        ("Like good soil that brings out its plants by its Lord's leave, a heart that does good is ready to *receive*.", 1.0)]),

    dict(bg="desert_dawn", move="in", ov=dict(t="card", lines=["People are not goods.", "Never sell the priceless.", "Every loss can be a step."]), lines=[
        ("So what does this part of the story leave us with?", 0.4),
        ("One. People are not goods. When we see others only for what we can gain from them, we become the water-drawer.", 0.4),
        ("Two. Never sell the priceless for a few coins. Your faith is worth more than anything this world can offer.", 0.4),
        ("Three. When you feel thrown away, overlooked, or sold short, remember Yusuf. What looked like loss was God *establishing* him.", 1.0)]),
    dict(bg="well_night", move="out", ov=dict(t="end"), lines=[
        ("Next time, part three: Yusuf's greatest test, and the refuge he sought in God.", 0.4),
        ("If this reminder helped you, share it with someone who needs it today.", 2.5)]),
]

# Shorts (9:16). Backgrounds are vertical images (key + "_v").
SHORTS = {
    "12-20": dict(verse="12:20", hook="Sold for a few coins", ar=AR20, en=EN20, ref="Quran 12:20",
        title="They Sold a Future Prophet for a Few Coins | Surah Yusuf 12:20 #Shorts",
        lines=[
            ("well_v", "They pulled a boy out of a well, and sold him for a few *silver coins*.", 0.3, None),
            ("coins_v", "And they sold him for a cheap price, a few dirhams, and they were uninterested in him.", 0.4, "verse"),
            ("coins_v", "Counted, not weighed. Large sums were weighed; counting meant only a *few* coins.", 0.3, None),
            ("nile_v", "That boy was Prophet Yusuf. One day he'd be trusted with the *storehouses of Egypt*.", 0.3, None),
            ("lamp_v", "So never sell the priceless for a few coins. The full story is on the channel.", 1.0, None)]),
    "12-21": dict(verse="12:21", hook="Every plan against him became God's plan", ar=AR21, en=EN21, ref="Quran 12:21",
        title="Every Plan Against Him Became God's Plan | Surah Yusuf 12:21 #Shorts",
        lines=[
            ("caravan_v", "His brothers threw him in a well. Traders sold him like *goods*.", 0.3, None),
            ("courtyard_v", "The man from Egypt who had bought him said to his wife: Give him an honourable place in the household.", 0.4, "verse"),
            ("stars_v", "The Quran says this is how God *established* Yusuf in the land.", 0.3, None),
            ("stars_v", "The verse ends by saying that God prevails over His affairs, though most people do not know.", 0.3, None),
            ("dawn_v", "Every plan against him became a step in *God's plan*. The full story is on the channel.", 1.0, None)]),
}
