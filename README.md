# عشق سے بقا تک — صوفیانہ سفر

Urdu narrated video project based on the supplied five-stage Sufi infographic.

## Production assets and structure
- `script/urdu-voiceover.md` — Urdu narration master script.
- `visuals/scene-plan.md` — visual direction and scene plan.
- `subtitles/urdu.srt` — Urdu subtitle file.
- `assets/opening-infographic.webp` — **required original infographic**; it must be added at this exact path before rendering.
- `render/render.py` — Urdu TTS, FFmpeg video, captions and ambient audio renderer.
- `.github/workflows/render-video.yml` — manual GitHub Actions render workflow.

## Render the MP4
1. Ensure the supplied infographic is present at `assets/opening-infographic.webp`.
2. Open the repository's **Actions** tab.
3. Select **Render Urdu Video** and click **Run workflow**.
4. Download the MP4 artifact named `ishq-se-baqa-tak-urdu-video` after the run succeeds.

The renderer uses the Microsoft Edge Urdu voice `ur-PK-AsadNeural`, a 1920×1080 H.264 MP4, the Urdu SRT captions and a quiet ambient audio bed. Review pronunciation, caption timing and audio balance before publication.

## Current production status and limitations
The narration, subtitle file, render script and workflow are in the repository. The original infographic was supplied in this chat, but it has **not yet been committed to the repository**; the render workflow will stop until that exact image is present at the path above. The current renderer uses the infographic as the visual throughout with a gentle zoom. It is not yet a multi-scene cinematic edit with five separately generated visual sequences and transitions.

## Editorial care
The poem's attribution to Bu Ali Shah Qalandar should be described as an attribution rather than a certainty unless verified against a reliable edition. The narration explains *fana* as the diminishing of ego and self-centredness in servitude to God—not a literal merging of Creator and creation.
