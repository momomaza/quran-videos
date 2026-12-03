# Daily Quran verse video pipeline

Scripts for the daily verse-by-verse videos (full 1920x1080 video + 1080x1920 Short).

- `progress.json` → `next` is the verse the daily run makes next. The run moves it forward only after the video is scheduled, so a failed day is never skipped.
- `gestures/` → 60 transparent 3D figurine poses (G001–G060) cut from `reference_sheet.png`; labels in `gestures.json`.
- `gestures.py` → picks one pose per narration line: an explicit ID as the 4th item of a LINES/SHORT_LINES entry, else a trigger phrase, else a calm default for the slide type. No figure on Arabic verse slides.
- Models/fonts are downloaded at run time (see the scheduled task).
