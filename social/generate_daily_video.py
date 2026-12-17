from datetime import datetime, timezone
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import subprocess, json, textwrap

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "social"
OUT.mkdir(exist_ok=True)
S = [
("The faceless service business","You can start a service business without becoming an influencer.","Businesses already have hours of videos sitting unused. Some need help turning those videos into short clips. Learn basic editing, create a few samples and offer a clear service to one type of customer. You do not need a big following to start conversations."),
("Followers aren't the first requirement","You don't need 10,000 followers to sell a useful service.","A service business works differently from an influencer business. Find someone with a problem, show that you can solve it and agree on the work. Start with one skill and one customer group."),
("One skill, several markets","One editing skill can serve more than one kind of business.","Podcast hosts, coaches, educators and local businesses may all need short-form video. Pick one niche first, learn what they need and build examples that match their content."),
("Don't build the website first","Before you spend days on a logo, do this.","Find 20 potential customers. Look at what they publish. Write down one specific way your service could help. A prettier website will not solve a problem nobody wants fixed."),
("Start with tools you already have","You can test this business without buying expensive software.","Use an editor, a cloud folder and a spreadsheet. Make three samples and see whether anyone wants the service. Upgrade only when a paid project gives you a reason."),
("The £1K maths","Here's one way to think about a £1,000 revenue target.","At £179 per project, six projects would be £1,074 gross revenue. That is not guaranteed and it is not profit. Track actual payments and costs."),
("Price the package clearly","Customers need to know exactly what they're buying.","State how many videos are included, how long the source footage can be, the delivery date and how revisions work. A clear package protects both you and the customer."),
("Talk to customers early","The best market research is a real conversation.","Ask creators what slows down their content process. Listen before pitching. Their answers tell you whether editing, captions, formatting or consistency is the problem worth solving."),
("Recurring work","A one-off project can become a monthly service.","After delivering good work, ask whether the customer needs clips every month. Only offer a workload you can reliably fulfil."),
("The beginner trap","Watching tutorials all day is not the same as building a business.","Learn enough to make a decent sample. Then show it to potential customers and ask for feedback. Improve from real responses instead of endlessly switching ideas."),
("Build a portfolio without clients","No clients yet? You can still demonstrate your editing.","Use footage you own or have permission to use. Make a podcast clip, an educational clip and a business clip. Label them as samples, not paid client results."),
("Where to find prospects","I'd start looking for customers here.","Search for smaller podcasts and educators who already publish long videos. Check whether they use short clips consistently. Record a specific observation before reaching out."),
("A respectful first message","Here's a simple structure for your first outreach message.","Mention one real detail from their content, explain the service in one sentence and ask if they'd like to see a sample. Keep it personal. Respect a decline or opt-out."),
("Three editing basics","Three simple things to check before delivering a clip.","Remove unnecessary pauses, make subtitles readable and ensure the opening clearly tells viewers what the clip is about. Watch the exported file all the way through."),
("Don't buy every tool","Your first client does not require a complicated tech stack.","Start with an editor, cloud storage and a way to track prospects and payments. Keep costs low until you know what customers actually need."),
("A realistic 30-day plan","Here's a practical way to use your first month.","Week one, learn and make samples. Week two, find prospects and begin outreach. Weeks three and four, improve your offer, talk to customers and deliver any work you win. Results vary."),
("You can start before you're an expert","You don't need to know every editing trick.","You do need to deliver what you promise. Start with simple edits, practise, get feedback and avoid selling advanced effects until you can do them well."),
("Faceless doesn't mean anonymous spam","You can market a service without showing your face.","Use screen recordings, editing demonstrations, captions and voiceovers. Be clear about what you offer and never fabricate results."),
("No reply isn't a verdict","Five unanswered messages do not prove the idea is bad.","Review whether the prospect fits, whether your message is relevant and whether your sample is strong. Stop contacting people who don't want messages."),
("Income claims need honesty","No guide can promise you a specific income in 30 days.","A real business takes skill, customer demand and consistent effort. Improve the offer, find suitable prospects and deliver reliably. Track actual collected revenue."),
("The system overview","What should a beginner actually set up first?","A niche, a service package, three portfolio samples, a prospect tracker, a payment process and a delivery checklist. Add automation after the process works manually."),
("The content repurposing gap","One long recording can contain several useful moments.","A podcast may include a practical tip, a strong opinion and a useful story. With permission and good editing, those can become separate short clips."),
("If I started from zero","I'd keep the first version of the business simple.","Choose one niche, learn one service, make three samples, contact five good-fit prospects each day and track responses. Don't spend money on tools until the need is real."),
("Organise before you grow","A spreadsheet can save you from losing track of leads and payments.","Track who you contacted, when to follow up, which package they chose and whether payment arrived. Keep expenses separate so you understand profit."),
("Introducing Faceless Fortune","Want a structured starting point for a faceless service business?","Faceless Fortune brings together a practical guide, client outreach templates, a tracker, a 60-day action plan and short-form content scripts. It is a toolkit, not a promise of income.")
]
def F(size,bold=False):
 p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
 return ImageFont.truetype(p,size)
def wrap(draw,txt,font,width):
 out=[]; line=""
 for w in txt.split():
  test=(line+" "+w).strip()
  if draw.textbbox((0,0),test,font=font)[2] <= width: line=test
  else:
   if line: out.append(line)
   line=w
 if line: out.append(line)
 return out
def card(path,label,heading,body,num):
 im=Image.new("RGB",(720,1280),(14,14,13)); d=ImageDraw.Draw(im)
 d.ellipse((480,-160,850,210),outline=(64,53,34),width=2); d.ellipse((-240,930,220,1390),outline=(48,42,31),width=2)
 d.text((64,68),"F  FACELESS FORTUNE",font=F(24,True),fill=(219,199,157)); d.line((64,125,656,125),fill=(100,82,51),width=2)
 d.text((64,180),label.upper(),font=F(20,True),fill=(174,153,111))
 y=270
 for line in wrap(d,heading,F(47,True),590): d.text((64,y),line,font=F(47,True),fill=(244,240,229)); y+=62
 d.line((64,y+25,164,y+25),fill=(191,161,103),width=4); y+=85
 for line in wrap(d,body,F(29),570): d.text((64,y),line,font=F(29),fill=(207,205,195)); y+=43
 d.text((64,1150),f"FIELD NOTE / {num:02d}",font=F(18,True),fill=(133,123,101))
 d.text((64,1190),"LEARN THE SKILL. BUILD THE SYSTEM.",font=F(16),fill=(119,118,109)); im.save(path)
now=datetime.now(timezone.utc); n=(now.timetuple().tm_yday-1)%len(S); title,hook,voice=S[n]
sent=[x.strip() for x in voice.split(".") if x.strip()]
beats=[". ".join(sent[:2]),". ".join(sent[2:4]),". ".join(sent[4:])]
labels=["THE HOOK","THE OPPORTUNITY","THE PRACTICAL STEP","KEEP IT REAL"]
headings=[title,"A real problem is the starting point.","Keep the first version simple.","Build from real feedback."]
bodies=[hook,beats[0],beats[1]+" "+beats[2],"Start with one niche, make three samples and learn from real feedback. Follow @FacelessFortune."]
for i in range(4): card(OUT/f"scene-{i+1}.png",labels[i],headings[i],bodies[i],n+1)
wav=OUT/"voice.wav"; subprocess.run(["espeak","-v","en-gb","-s","150","-p","42","-a","165","-w",str(wav),voice],check=True)
video=OUT/"latest.mp4"; cmd=["ffmpeg","-y"]
for i in range(4): cmd += ["-loop","1","-framerate","24","-t","6","-i",str(OUT/f"scene-{i+1}.png")]
cmd += ["-i",str(wav)]
filters=[f"[{i}:v]scale=720:1280,zoompan=z='min(zoom+0.00035,1.035)':d=144:s=720x1280:fps=24,setsar=1[v{i}]" for i in range(4)]
filters += ["[v0][v1][v2][v3]concat=n=4:v=1:a=0,format=yuv420p[v]","[4:a]apad=pad_dur=3,atrim=0:24,volume=1[a]"]
cmd += ["-filter_complex",";".join(filters),"-map","[v]","-map","[a]","-t","24","-r","24","-c:v","libx264","-preset","veryfast","-b:v","850k","-maxrate","1000k","-bufsize","1700k","-c:a","aac","-b:a","128k","-movflags","+faststart",str(video)]
subprocess.run(cmd,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
caption=f"{hook} Practical steps for building a short-form video editing service. No guaranteed results — just skills, useful work and consistent effort. #FacelessBusiness #VideoEditing #SideHustleUK #SmallBusiness"
manifest={"date":now.strftime("%Y-%m-%d"),"script_number":n+1,"title":title,"hook":hook,"caption":caption,"video":"latest.mp4","duration_seconds":24,"format":"9:16 MP4","voice":"eSpeak en-GB synthetic narration","ai_disclosure":True}
(OUT/"latest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps(manifest,ensure_ascii=False))
