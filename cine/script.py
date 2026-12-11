# Paradise Short: Quran 76:13. Narration adapted (original wording) from the commentary on
# theoceanofthequran.org/76-13 (EQTP). Translation: Ali Quli Qarai. Arabic: Tanzil (CC BY 3.0).
VERSE_AR = "مُّتَّكِـِٔينَ فِيهَا عَلَى ٱلْأَرَآئِكِ ۖ لَا يَرَوْنَ فِيهَا شَمْسًا وَلَا زَمْهَرِيرًا"
VERSE_EN = "Reclining therein on couches. They will find in it neither any [scorching] sun, nor any [biting] cold."
PH = {"zamharir": "zamhaɹˈiːɹ", "insan": "ɪnsˈɑːn"}
LINES = [  # (clip, text, pause)
 (1, "In Paradise, there is no sun. So where does all that light come from?", 0.5),
 (2, "The Quran says: reclining therein on couches. They will find in it neither any scorching sun, nor any biting cold.", 0.5),
 (2, "Resting like kings, with nothing to tire them, and nothing to fear.", 0.3),
 (3, "No heat that burns. No cold that bites. Only gentle, perfect air.", 0.4),
 (4, "And the word for cold, zamharir, can also mean the moon. Neither sun nor moon, because Paradise shines with a light of its own.", 0.4),
 (5, "Its calm sky mirrors the hearts of its people. No storms within, only peace.", 0.4),
 (6, "Surah al-Insan, verse thirteen. Follow for one verse a day.", 0.8),
]

CINE = dict(
    kicker="SURAH AL-INSAN · VERSE 13",
    hook="No sun in Paradise? So where does the light come from?",
    verse_ref="Quran 76:13",
    end_title="One verse a day. Follow so you don't miss tomorrow's.",
    credits=["Adapted from the commentary on 76:13 in The Ocean of the Quran (EQTP)",
             "Translation: Ali Quli Qarai · Arabic text: Tanzil Project (CC BY 3.0)",
             "Visuals: AI-generated imagery (Higgsfield)"],
    shots=[(1, 0.0, 5.0), (2, 5.0, 13.3), (6, 13.3, 18.0), (3, 18.0, 23.5), (4, 23.5, 32.5), (5, 32.5, 38.4), (1, 38.4, 45.0)],
    hook_until=4.8, verse_window=(5.0, 13.4), end_from=38.6,
)
