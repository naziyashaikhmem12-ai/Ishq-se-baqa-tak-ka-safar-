# عشق سے بقا تک — صوفیانہ سفر

Urdu narrated explainer-video project exploring five spiritual stages: جمال و محویت، وصال و قرب، غلامی و خاکساری، فنا و مجاہدہ، and سرمستی و بقا.

## Project contents
- `script/urdu-voiceover.md` — Urdu narration draft.
- `visuals/scene-plan.md` — Full HD cinematic scene plan.
- `subtitles/urdu.srt` — Urdu subtitle starter.
- `render/render.py` — Edge TTS + FFmpeg starter renderer.
- `.github/workflows/render-video.yml` — Manual GitHub Actions workflow.

## Important: add the opening infographic
Upload the approved infographic from the earlier conversation to `assets/opening-infographic.png`. The source image itself was not available in the current working session, so it has not been substituted. The renderer will stop with a clear message until this image is added.

## Generate an MP4
1. Open the repository's **Actions** tab.
2. Select **Render Urdu Video**.
3. Click **Run workflow**.
4. Download `ishq-se-baqa-tak-urdu-video` from the completed run's Artifacts.

The workflow uses Microsoft Edge TTS voice `ur-PK-AsadNeural`, then FFmpeg to produce a 1920×1080 MP4. Review pronunciation and timing before publication.

## Current production limitation
This is a working starter pipeline, not yet the requested finished 5–7 minute cinematic edit. The current renderer uses the opening infographic as a single still image with a slow zoom for the duration of the narration; it does not yet assemble the five separate cinematic scenes, timed transitions, or background music. The detailed scene plan is provided for the next production pass.

## Editorial care
The poem's attribution should be checked against a reliable edition before being stated as certain. The script explains *fana* as the diminishing of ego and self-centredness in servitude to God—not a literal merging of Creator and creation.
