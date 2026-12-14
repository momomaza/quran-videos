# Daily cinematic Short. Copy to <day folder>/episode.py, fill in, then: python3 <W>/cine.py prep short <s>-<v>
# Narration: ORIGINAL wording adapted from notes/<file>.md section "=== s:v ===" (The Ocean of the Quran, EQTP).
# Quran text: Ali Quli Qarai, ONLY the English given in the notes (keep "[…]" where the notes cut it).
# *word* = gold caption highlight (asterisks are not spoken). Spell Arabic terms simply in narration (e.g. "bidaa-ah" is handled
# for a few known words in cine.py; otherwise write a plain-English spelling the voice can read).

AR = "<Arabic of the verse from the notes; if very long, only the part that matches EN>"
EN = "<Qarai's English from the notes, exactly; fragment + […] if the notes cut it>"

META = dict(
    title="<not used for Shorts>",
    next_text="",
    short_title="<max 100 chars, curiosity-led, accurate, ends with #Shorts>",
    tags=["Quran", "<Surah name>", "Quran <s>:<v>", "Quran Shorts", "Islamic reminders", "<topic>", "<topic>", "Quran stories"],
    image_prompts={
        # key: prompt. 3-4 vertical images. Places, objects, light, landscapes ONLY.
        "<key1>_v": "Vertical cinematic film still, <scene>, film grain, muted teal and amber colour grade, painterly realism, no people, no faces, no text",
        "<key2>_v": "...",
        "<key3>_v": "...",
    },
)

SHORTS = {
    "<s>-<v>": dict(verse="<s>:<v>", hook="<3-7 word on-screen hook>", ar=AR, en=EN, ref="Quran <s>:<v>",
        title=META["short_title"],
        lines=[
            # (image key, narration, pause after, "verse" on the line that reads the verse, else None)
            ("<key1>_v", "<hook line: a surprising, accurate question or fact>", 0.3, None),
            ("<key2>_v", "<the verse in Qarai's words, as in EN without brackets/ellipsis>", 0.4, "verse"),
            ("<key2>_v", "<one insight from the notes, attributed as the notes attribute it>", 0.3, None),
            ("<key3>_v", "<the lesson / payoff>. The full story is on the channel.", 1.0, None),
        ]),
}
