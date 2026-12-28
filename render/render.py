from pathlib import Path
import asyncio
import subprocess
import edge_tts

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "script" / "urdu-voiceover.md"
AUDIO = ROOT / "narration.mp3"
IMAGE = ROOT / "assets" / "opening-infographic.png"
OUT = ROOT / "ishq-se-baqa-tak-urdu.mp4"
VOICE = "ur-PK-AsadNeural"

def narration_text():
    lines = SCRIPT.read_text(encoding="utf-8").splitlines()
    return "\n".join(line for line in lines if line.strip() and not line.startswith("#") and not line.startswith("###"))

async def make_audio():
    await edge_tts.Communicate(narration_text(), VOICE, rate="-5%").save(str(AUDIO))

def main():
    asyncio.run(make_audio())
    if not IMAGE.exists():
        raise SystemExit("Missing assets/opening-infographic.png. Upload the approved infographic before rendering.")
    cmd = ["ffmpeg","-y","-loop","1","-framerate","25","-i",str(IMAGE),"-i",str(AUDIO),
           "-vf","scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,zoompan=z='min(zoom+0.00015,1.08)':d=1:s=1920x1080:fps=25",
           "-c:v","libx264","-tune","stillimage","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest",str(OUT)]
    subprocess.run(cmd, check=True)
    print(f"Created {OUT}")

if __name__ == "__main__":
    main()
