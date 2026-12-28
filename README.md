# عشق سے بقا تک — صوفیانہ سفر

Urdu narrated video project based on the supplied five-stage Sufi infographic.

## Project files
- `script/urdu-voiceover.md` — Urdu narration master script.
- `visuals/scene-plan.md` — visual direction and scene plan.
- `subtitles/urdu.srt` — Urdu subtitles.
- `assets/opening-infographic.webp` — required original infographic.
- `render/render.py` — Urdu TTS, FFmpeg video, captions and ambient audio renderer.
- `.github/workflows/render-video.yml` — automatic and manual GitHub Actions render.

## One required upload
The original infographic must be added to this repository at exactly:
`assets/opening-infographic.webp`

On GitHub: open the repository → **Add file** → **Upload files** → upload the supplied infographic, rename it to `opening-infographic.webp` if needed, and commit it to `main`.

After that commit, GitHub Actions automatically starts **Render Urdu Video**. Open **Actions**, select the newest run, and download the artifact named `ishq-se-baqa-tak-urdu-video` when it succeeds.

## Output
The renderer produces a 1920×1080 H.264 MP4 with Urdu narration using Microsoft Edge voice `ur-PK-AsadNeural`, Urdu SRT captions, and a quiet ambient audio bed. Review pronunciation, caption timing and audio balance before publication.

## Current production limitations
The current renderer keeps the original infographic visible from the first frame with a gentle zoom. It is not yet a five-scene cinematic edit with separately generated visual sequences and transitions.

## Editorial care
The poem's attribution to Bu Ali Shah Qalandar should be presented as an attribution rather than a certainty unless verified against a reliable edition. `Fana` is explained as the diminishing of ego and self-centredness in servitude to God—not a literal merging of Creator and creation.
