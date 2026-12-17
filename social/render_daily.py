#!/usr/bin/env python3
"""Create a daily, text-led Faceless Fortune TikTok with free system tools."""
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import subprocess, json, shutil

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "social"
OUT.mkdir(exist_ok=True)
TODAY = datetime.now(ZoneInfo("Europe/London")).date()
DAY = TODAY.toordinal()
TOPICS = [
("START WITH ONE PROBLEM","Don't start by making a random digital product. Find one clear problem a specific customer already has, then build a useful service around solving it.","Choose one audience. Write down one problem they mention repeatedly. Build your first offer around that."),
("MAKE THE OFFER CLEAR","A customer should understand what they get before they pay. Vague packages create confusion and awkward revisions.","State the number of clips, video length, turnaround, captions and revision limit. Keep the scope simple."),
("BUILD THREE SAMPLES","You don't need a huge portfolio to begin. Three focused examples can show a potential client what your editing style looks like.","Use footage you own or have permission to edit. Make three short vertical samples for one niche."),
("FIND GOOD-FIT CLIENTS","Sending the same message to everyone is not a strategy. Look for businesses already publishing long videos that could become useful short clips.","Pick one niche. Find five relevant prospects. Mention one genuine detail about their existing content."),
("TRACK REAL NUMBERS","Revenue is not profit. If you only track sales, you won't know what the business is actually keeping.","Record payments received, software costs, fees, refunds and time spent. Review the numbers weekly."),
("SET REVISION LIMITS","Unlimited revisions can turn a small editing job into an endless project. Set expectations before the work starts.","Agree the deliverables, one consolidated revision round, feedback deadline and final delivery format."),
("FOLLOW UP RESPECTFULLY","A follow-up should be useful, not pushy. People get busy, and not every prospect will be interested.","Send one polite follow-up with a relevant observation. If they decline or opt out, leave it there."),
("DELIVER LIKE A PRO","Good editing is only part of the service. Organised delivery makes the whole experience easier for a client.","Name files clearly, keep source and final folders separate, and send a short note listing what's included."),
("PRICE THE WORK PROPERLY","A price only makes sense when the scope is clear. Don't promise views, leads or viral results you cannot control.","Estimate the time required, define exactly what's included, and make sure the price covers your costs."),
("IMPROVE FROM FEEDBACK","If prospects reply but don't buy, don't just send more messages. Find out what part of the offer isn't clear or useful.","Track objections, look for patterns, and improve one part of your offer at a time.")
]
HOOK, NARRATION, ACTION = TOPICS[DAY % len(TOPICS)]
W,H=720,1280
BG=(14,14,13); IVORY=(242,237,225); GOLD=(190,160,105); MUTED=(164,159,148)
FONT_DIR="/usr/share/fonts/truetype/dejavu"
REG=f"{FONT_DIR}/DejaVuSans.ttf"; BOLD=f"{FONT_DIR}/DejaVuSans-Bold.ttf"
def font(path,size): return ImageFont.truetype(path,size)
def wrap(draw,text,fnt,max_width):
    words=text.split(); lines=[]; line=""
    for word in words:
        candidate=(line+" "+word).strip()
        if draw.textbbox((0,0),candidate,font=fnt)[2]<=max_width: line=candidate
        else:
            if line: lines.append(line)
            line=word
    if line: lines.append(line)
    return lines
def scene(kicker,title,body,footer,path,index):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    d.rectangle((54,72,666,74),fill=GOLD)
    d.text((56,108),"FACELESS FORTUNE  /  FIELD NOTES",font=font(BOLD,18),fill=GOLD)
    d.text((56,174),kicker.upper(),font=font(REG,18),fill=MUTED)
    y=280
    for line in wrap(d,title,font(BOLD,54),600):
        d.text((56,y),line,font=font(BOLD,54),fill=IVORY); y+=72
    y+=32
    for line in wrap(d,body,font(REG,28),600):
        d.text((58,y),line,font=font(REG,28),fill=(205,200,189)); y+=44
    d.rectangle((56,1050,664,1052),fill=(76,70,60))
    d.text((56,1080),footer,font=font(REG,18),fill=MUTED)
    d.text((56,1160),f"{index:02d}  /  04",font=font(BOLD,18),fill=GOLD)
    d.text((56,1200),"PRACTICAL SKILLS. NO INCOME PROMISES.",font=font(REG,14),fill=MUTED)
    im.save(path)
slides=[
("A SIMPLE BUSINESS LESSON",HOOK,"A practical starting point for anyone learning to build a small service business.","SAVE THIS FOR YOUR FIRST STEP."),
("WHY IT MATTERS","CLARITY BEATS HYPE",NARRATION,"KEEP THE OFFER USEFUL AND HONEST."),
("TRY THIS TODAY","ONE SMALL ACTION",ACTION,"START SMALL. LEARN FROM REAL PEOPLE."),
("FOLLOW FOR PRACTICAL TIPS","BUILD THE SKILL FIRST","Follow @FacelessFortune for beginner-friendly lessons on finding clients, editing short videos and building a repeatable service.","FACELESS FORTUNE  •  THE STARTER SYSTEM")
]
imgs=[]
for i,(k,t,b,f) in enumerate(slides,1):
    p=OUT/f"scene_{i}.png"; scene(k,t,b,f,p,i); imgs.append(p)
voice=f"{HOOK}. {NARRATION}. Here's what to do. {ACTION}. Follow Faceless Fortune for practical beginner tips."
audio=OUT/"narration.wav"
engine=shutil.which("espeak-ng") or shutil.which("espeak")
if not engine: raise SystemExit("Install espeak-ng first")
subprocess.run([engine,"-v","en-gb","-s","145","-a","165","-w",str(audio),voice],check=True)
concat=OUT/"slides.txt"
with concat.open("w") as f:
    for p in imgs: f.write(f"file '{p.as_posix()}'\nduration 6\n")
    f.write(f"file '{imgs[-1].as_posix()}'\n")
video=OUT/"faceless-fortune-daily.mp4"
subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(concat),"-i",str(audio),"-vf","fps=24,format=yuv420p","-t","24","-c:v","libx264","-preset","veryfast","-crf","24","-c:a","aac","-b:a","128k","-shortest","-movflags","+faststart",str(video)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
caption=f"{HOOK.title()}. Practical steps for building a short-form video editing service. No guaranteed results — just skills, useful work and consistent effort. #FacelessBusiness #VideoEditing #SideHustleUK #SmallBusiness"
manifest={"date":str(TODAY),"title":HOOK.title(),"caption":caption,"narration":voice,"release_asset":"faceless-fortune-daily.mp4","ai_disclosure":True,"video_seconds":24}
(OUT/"latest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"date":str(TODAY),"video":str(video),"bytes":video.stat().st_size,"caption":caption}))
