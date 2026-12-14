# Daily Quran verse video pipeline

Scripts for the daily verse-by-verse videos (full 1920x1080 video + 1080x1920 Short).

- `progress.json` → `next` is the verse the daily run makes next. The run moves it forward only after the video is scheduled, so a failed day is never skipped.
- `gestures/` → 60 transparent 3D figurine poses (G001–G060) cut from `reference_sheet.png`; labels in `gestures.json`.
- `gestures.py` → picks one pose per narration line: an explicit ID as the 4th item of a LINES/SHORT_LINES entry, else a trigger phrase, else a calm default for the slide type. No figure on Arabic verse slides.
- Models/fonts are downloaded at run time (see the scheduled task).

## New cinematic format (from 14 Dec 2026)

- `cine.py` renders both formats from AI stills (Higgsfield) with slow camera moves, Arabic verse panels, highlighted captions and a Kokoro voice.
  `prep` (voice + overlays + captions) runs anywhere with Kokoro; `render`/`finish` need only numpy, Pillow, ffmpeg and the images, so they can run in Higgsfield's cloud workspace when the image host is blocked here.
- Weekly long episodes (one complete scene, 6–10 min) are made in live sessions; scripts are kept in `episodes/`.
- The daily scheduled run makes only the vertical Short, from `DAILY_SHORT_TEMPLATE.py`. `progress.json` → `next_short` is the next verse for Shorts; `next_episode` is the first verse of the next long episode.
- The old slide pipeline (render.py, slides.py, short.py, gestures) is kept for reference only.
