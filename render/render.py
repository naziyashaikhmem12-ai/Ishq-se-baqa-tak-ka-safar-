from pathlib import Path
import asyncio
import subprocess
import edge_tts

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "script" / "urdu-voiceover.md"
SUBTITLES = ROOT / "subtitles" / "urdu.srt"
IMAGE = ROOT / "assets" / "opening-infographic.webp"
AUDIO = ROOT / "narration.mp3"
OUT = ROOT / "ishq-se-baqa-tak-urdu.mp4"
VOICE = "ur-PK-AsadNeural"


def narration_text():
    lines = SCRIPT.read_text(encoding="utf-8").splitlines()
    return "\n".join(
        line for line in lines
        if line.strip() and not line.startswith("#")
    )


async def make_audio():
    await edge_tts.Communicate(
        narration_text(), VOICE, rate="-5%", volume="+0%"
    ).save(str(AUDIO))


def main():
    if not IMAGE.exists():
        raise SystemExit(
            "Missing assets/opening-infographic.webp. "
            "Add the supplied infographic at this exact path before rendering."
        )
    if not SUBTITLES.exists():
        raise SystemExit("Missing subtitles/urdu.srt.")

    asyncio.run(make_audio())
    # The original infographic remains visible from frame one. Captions are
    # burned in using Noto Naskh Arabic; a very soft pink-noise bed adds ambience.
    subtitle_filter = (
        "subtitles='subtitles/urdu.srt':"
        "force_style='FontName=Noto Naskh Arabic,FontSize=25,"
        "PrimaryColour=&H00FFFFFF,OutlineColour=&H00120B05,"
        "BorderStyle=3,Outline=2,Shadow=0,Alignment=2,MarginV=48'"
    )
    video_filter = (
        "scale=1920:1080:force_original_aspect_ratio=decrease,"
        "pad=1920:1080:(ow-iw)/2:(oh-ih)/2,"
        "zoompan=z='min(zoom+0.00012,1.07)':d=1:s=1920x1080:fps=25,"
        + subtitle_filter
    )
    cmd = [
        "ffmpeg", "-y",
        "-loop", "1", "-framerate", "25", "-i", str(IMAGE),
        "-i", str(AUDIO),
        "-f", "lavfi", "-i", "anoisesrc=color=pink:amplitude=0.018:sample_rate=44100",
        "-filter_complex",
        "[1:a]volume=1.0[voice];[2:a]lowpass=f=420,volume=0.10[amb];"
        "[voice][amb]amix=inputs=2:duration=first:dropout_transition=2[aout]",
        "-vf", video_filter,
        "-map", "0:v", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "19",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
        "-shortest", "-movflags", "+faststart", str(OUT)
    ]
    subprocess.run(cmd, cwd=ROOT, check=True)
    print(f"Created {OUT}")


if __name__ == "__main__":
    main()
