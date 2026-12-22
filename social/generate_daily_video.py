from datetime import datetime, timezone
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import subprocess, json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "social"
OUT.mkdir(exist_ok=True)

# Scripts designed to sell the system while still giving real value.
# Rotate daily. Keep honest – no income guarantees.
SCRIPTS = [
    {
        "title": "You don’t need to be an influencer",
        "hook": "Most faceless advice tells you to grow an audience first.",
        "body": "There’s another path: sell a useful service. Creators and businesses already have long videos sitting unused. Many need help turning them into short clips. Learn basic editing, make a few samples, and offer a clear package. You don’t need thousands of followers to start conversations.",
        "cta": "Faceless Fortune is the practical system for this approach."
    },
    {
        "title": "One skill can serve multiple markets",
        "hook": "You only need one editing skill to start.",
        "body": "Podcast hosts, coaches, educators and local businesses all need short-form content. Pick one niche first. Learn what they struggle with. Build three samples that match their content. Then start conversations with people who already publish long videos.",
        "cta": "The system shows you how to choose a lane and package the service."
    },
    {
        "title": "Don’t build the website first",
        "hook": "A prettier site won’t fix a problem nobody wants solved.",
        "body": "Before you spend days on branding, find 15–20 potential customers. Look at what they publish. Write down one specific way your editing service could help. Then make samples and reach out. Real conversations beat perfect logos.",
        "cta": "Faceless Fortune includes the outreach process and message templates."
    },
    {
        "title": "Price the package clearly",
        "hook": "Vague offers create awkward conversations.",
        "body": "State exactly how many videos are included, maximum source length, delivery time, and how revisions work. Clear packages protect both you and the client. Start with one or two simple offers instead of ten complicated ones.",
        "cta": "The system gives you ready-to-use package and pricing examples."
    },
    {
        "title": "Start with tools you already have",
        "hook": "You don’t need expensive software to test this.",
        "body": "An editor, a cloud folder and a simple tracker are enough to begin. Make three samples. See whether anyone wants the service. Upgrade tools only when a paid project gives you a real reason.",
        "cta": "Keep costs low until the process actually works."
    },
    {
        "title": "The beginner trap",
        "hook": "Watching tutorials is not the same as building a business.",
        "body": "Learn enough to make a decent sample. Then show it to potential customers and ask for feedback. Improve from real responses instead of endlessly switching ideas or tools.",
        "cta": "The 30–60 day roadmap forces action instead of more research."
    },
    {
        "title": "Where to find your first clients",
        "hook": "I’d start looking here.",
        "body": "Search for smaller podcasts, educators and coaches who already publish long videos but rarely post short clips. Record one specific observation about their content before you message them. Personal beats generic every time.",
        "cta": "Faceless Fortune includes prospecting steps and message frameworks."
    },
    {
        "title": "A respectful first message",
        "hook": "Here’s a simple structure that doesn’t feel spammy.",
        "body": "Mention one real detail from their content. Explain the service in one clear sentence. Ask if they’d like to see a short sample. Keep it personal. Respect a decline or opt-out immediately.",
        "cta": "Templates are included so you can adapt them quickly."
    },
    {
        "title": "Recurring work is the goal",
        "hook": "A one-off project can become monthly income.",
        "body": "After delivering good work, ask whether the client needs clips every month. Only offer a workload you can reliably fulfil. Consistency builds trust faster than big one-time promises.",
        "cta": "The system covers both one-off and monthly package structures."
    },
    {
        "title": "No reply isn’t a verdict",
        "hook": "Five unanswered messages do not prove the idea is bad.",
        "body": "Review whether the prospect is a good fit, whether your message was relevant, and whether your sample is strong enough. Improve the approach. Stop contacting people who don’t want messages.",
        "cta": "Track everything so you can see what actually moves the needle."
    },
    {
        "title": "Income claims need honesty",
        "hook": "No guide can promise you a specific income in 30 days.",
        "body": "A real service business takes skill, customer demand and consistent effort. Improve the offer, find suitable prospects, and deliver reliably. Track actual collected revenue — not hopeful projections.",
        "cta": "Faceless Fortune is a system, not a guarantee."
    },
    {
        "title": "What to set up first",
        "hook": "If I started from zero today, I’d keep it simple.",
        "body": "One niche. One clear service package. Three portfolio samples. A prospect tracker. A payment method. A delivery checklist. Add automation and fancy tools only after the manual process works.",
        "cta": "That’s exactly what the Faceless Fortune system is built around."
    },
]

def get_font(size, bold=False):
    path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(path, size)

def wrap_text(draw, text, font, max_width):
    lines = []
    line = ""
    for word in text.split():
        test = (line + " " + word).strip()
        if draw.textbbox((0, 0), test, font=font)[2] <= max_width:
            line = test
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines

def make_card(path, label, heading, body, num):
    im = Image.new("RGB", (720, 1280), (14, 14, 13))
    d = ImageDraw.Draw(im)

    # subtle decorative circles
    d.ellipse((480, -160, 850, 210), outline=(64, 53, 34), width=2)
    d.ellipse((-240, 930, 220, 1390), outline=(48, 42, 31), width=2)

    # brand
    d.text((64, 68), "F  FACELESS FORTUNE", font=get_font(24, True), fill=(219, 199, 157))
    d.line((64, 125, 656, 125), fill=(100, 82, 51), width=2)

    # label
    d.text((64, 180), label.upper(), font=get_font(20, True), fill=(174, 153, 111))

    # heading
    y = 270
    for line in wrap_text(d, heading, get_font(44, True), 590):
        d.text((64, y), line, font=get_font(44, True), fill=(244, 240, 229))
        y += 58

    d.line((64, y + 20, 164, y + 20), fill=(191, 161, 103), width=4)
    y += 70

    # body
    for line in wrap_text(d, body, get_font(28), 570):
        d.text((64, y), line, font=get_font(28), fill=(207, 205, 195))
        y += 42

    # footer
    d.text((64, 1150), f"FIELD NOTE / {num:02d}", font=get_font(18, True), fill=(133, 123, 101))
    d.text((64, 1190), "LEARN THE SKILL. BUILD THE SYSTEM.", font=get_font(16), fill=(119, 118, 109))

    im.save(path)

# Pick today’s script
now = datetime.now(timezone.utc)
n = (now.timetuple().tm_yday - 1) % len(SCRIPTS)
script = SCRIPTS[n]

title = script["title"]
hook = script["hook"]
body = script["body"]
cta = script["cta"]

# Four scenes
scenes = [
    ("THE HOOK", title, hook),
    ("THE REALITY", "A real problem is the starting point.", body[:180] + "…" if len(body) > 180 else body),
    ("THE APPROACH", "Keep the first version simple.", "One niche. Clear packages. Real samples. Personal outreach. Improve from feedback instead of theory."),
    ("NEXT STEP", "Ready for a structured system?", cta + " Link in bio / Faceless Fortune."),
]

for i, (label, heading, text) in enumerate(scenes):
    make_card(OUT / f"scene-{i+1}.png", label, heading, text, n + 1)

# Voiceover – full spoken script
voice_text = f"{hook} {body} {cta}"
wav = OUT / "voice.wav"
subprocess.run(
    ["espeak", "-v", "en-gb", "-s", "148", "-p", "40", "-a", "160", "-w", str(wav), voice_text],
    check=True
)

# Build video
video = OUT / "latest.mp4"
cmd = ["ffmpeg", "-y"]
for i in range(4):
    cmd += ["-loop", "1", "-framerate", "24", "-t", "6", "-i", str(OUT / f"scene-{i+1}.png")]
cmd += ["-i", str(wav)]

filters = [
    f"[{i}:v]scale=720:1280,zoompan=z='min(zoom+0.00035,1.035)':d=144:s=720x1280:fps=24,setsar=1[v{i}]"
    for i in range(4)
]
filters += [
    "[v0][v1][v2][v3]concat=n=4:v=1:a=0,format=yuv420p[v]",
    "[4:a]apad=pad_dur=3,atrim=0:24,volume=1[a]"
]

cmd += [
    "-filter_complex", ";".join(filters),
    "-map", "[v]", "-map", "[a]",
    "-t", "24", "-r", "24",
    "-c:v", "libx264", "-preset", "veryfast",
    "-b:v", "850k", "-maxrate", "1000k", "-bufsize", "1700k",
    "-c:a", "aac", "-b:a", "128k",
    "-movflags", "+faststart",
    str(video)
]
subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

caption = (
    f"{hook} "
    f"Practical system for building a faceless short-form content service. "
    f"No income guarantees — just skills, process and consistent effort. "
    f"#FacelessBusiness #VideoEditing #SideHustle #ContentCreator"
)

manifest = {
    "date": now.strftime("%Y-%m-%d"),
    "script_number": n + 1,
    "title": title,
    "hook": hook,
    "caption": caption,
    "video": "latest.mp4",
    "duration_seconds": 24,
    "format": "9:16 MP4",
    "voice": "eSpeak en-GB synthetic narration",
    "ai_disclosure": True
}
(OUT / "latest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(manifest, ensure_ascii=False))
