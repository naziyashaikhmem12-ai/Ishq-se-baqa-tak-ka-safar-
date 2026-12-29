from pathlib import Path
import asyncio, subprocess, tempfile
from PIL import Image, ImageEnhance, ImageFilter
import edge_tts

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/"script/urdu-voiceover.md"
SUBTITLES=ROOT/"subtitles/urdu.srt"
IMAGE=ROOT/"assets/opening-infographic.webp"
SCENE_DIR=ROOT/"assets/scenes"
AUDIO=ROOT/"narration-v2.mp3"
OUT=ROOT/"ishq-se-baqa-tak-urdu-v2.mp4"
VOICE="ur-PK-AsadNeural"
PANEL_BOXES=[
 (0.025,0.39,0.19,0.83),(0.215,0.39,0.385,0.83),
 (0.415,0.39,0.585,0.83),(0.615,0.39,0.785,0.83),
 (0.815,0.39,0.985,0.83)
]

def narration_text():
 lines=SCRIPT.read_text(encoding="utf-8").splitlines()
 return "\n".join(x for x in lines if x.strip() and not x.startswith("#"))

async def make_audio():
 await edge_tts.Communicate(narration_text(),VOICE,rate="-8%",volume="+0%").save(str(AUDIO))

def duration(path):
 return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","default=noprint_wrappers=1:nokey=1",str(path)],text=True).strip())

def make_scene_plates():
 SCENE_DIR.mkdir(parents=True,exist_ok=True)
 im=Image.open(IMAGE).convert("RGB"); w,h=im.size
 for i,(x1,y1,x2,y2) in enumerate(PANEL_BOXES,1):
  crop=im.crop((int(w*x1),int(h*y1),int(w*x2),int(h*y2)))
  W,H=1920,1080; scale=max(W/crop.width,H/crop.height)
  bg=crop.resize((int(crop.width*scale),int(crop.height*scale)),Image.Resampling.LANCZOS)
  l,t=(bg.width-W)//2,(bg.height-H)//2
  bg=bg.crop((l,t,l+W,t+H)).filter(ImageFilter.GaussianBlur(30))
  fg=crop.copy(); fg.thumbnail((W-120,H-100),Image.Resampling.LANCZOS)
  bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2))
  ImageEnhance.Contrast(bg).enhance(1.08).save(SCENE_DIR/f"stage-{i:02d}.jpg",quality=93,optimize=True)

def main():
 if not IMAGE.exists() or not SUBTITLES.exists(): raise SystemExit("Missing infographic or subtitles.")
 make_scene_plates(); asyncio.run(make_audio()); audio_duration=duration(AUDIO)
 stage=max(12.0,(audio_duration-18.0)/5.0)
 durations=[8.0]+[stage]*5+[max(10.0,audio_duration-8.0-5*stage)]
 sources=[IMAGE]+[SCENE_DIR/f"stage-{i:02d}.jpg" for i in range(1,6)]+[IMAGE]
 with tempfile.TemporaryDirectory() as td:
  td=Path(td); clips=[]
  for i,(src,sec) in enumerate(zip(sources,durations)):
   clip=td/f"scene-{i:02d}.mp4"
   vf=("scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,"
       "zoompan=z='min(zoom+0.00016,1.045)':d=1:s=1920x1080:fps=25,setsar=1,format=yuv420p")
   subprocess.run(["ffmpeg","-y","-loop","1","-framerate","25","-i",str(src),"-t",f"{sec:.3f}","-vf",vf,"-an","-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p",str(clip)],check=True)
   clips.append(clip)
  listing=td/"concat.txt"; listing.write_text("".join(f"file '{p.as_posix()}'\n" for p in clips),encoding="utf-8")
  silent=td/"visuals.mp4"
  subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(listing),"-c","copy",str(silent)],check=True)
  sub=("subtitles='subtitles/urdu.srt':force_style='FontName=Noto Naskh Arabic,FontSize=25,"
       "PrimaryColour=&H00FFFFFF,OutlineColour=&H00120B05,BorderStyle=3,Outline=2,Shadow=0,Alignment=2,MarginV=48'")
  subprocess.run(["ffmpeg","-y","-i",str(silent),"-i",str(AUDIO),"-f","lavfi","-i","anoisesrc=color=pink:amplitude=0.012:sample_rate=44100",
   "-filter_complex",f"[0:v]{sub}[v];[1:a]volume=1.0[voice];[2:a]lowpass=f=420,volume=0.045[amb];[voice][amb]amix=inputs=2:duration=first:dropout_transition=2[aout]",
   "-map","[v]","-map","[aout]","-t",f"{audio_duration:.3f}","-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",str(OUT)],cwd=ROOT,check=True)
 print(f"Created {OUT} with five distinct visual chapters; narration {audio_duration:.1f}s")

if __name__=="__main__": main()
