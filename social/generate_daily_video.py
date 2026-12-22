#!/usr/bin/env python3
"""
Faceless Fortune – free daily short-form video generator
Improved free version: faster cuts, stronger hooks, better motion, less flat.
Still 100% free (Pillow + ffmpeg + eSpeak).
"""

from datetime import datetime, timezone
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import subprocess, json, math, random

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "social"
OUT.mkdir(exist_ok=True)

# High-retention style scripts (short, punchy, hook-first)
SCRIPTS = [
    {
        "hook": "You don’t need to show your face to make money online.",
        "lines": [
            "Most people think you have to become an influencer.",
            "There’s another way: sell a useful service.",
            "Creators already have long videos sitting unused.",
            "They need short clips. You can make them.",
            "No big following required. Just skill + outreach."
        ],
        "cta": "Faceless Fortune shows you the exact system."
    },
    {
        "hook": "Stop building the website first.",
        "lines": [
            "A pretty site won’t save a bad offer.",
            "Find 15 potential customers first.",
            "Look at what they already post.",
            "Write one clear way you can help.",
            "Then make samples and message them."
        ],
        "cta": "The system includes the outreach process."
    },
    {
        "hook": "One editing skill can serve multiple niches.",
        "lines": [
            "Podcasts. Coaches. Educators. Local businesses.",
            "They all need short-form content.",
            "Pick one niche to start.",
            "Make three strong samples.",
            "Then start conversations."
        ],
        "cta": "Clear packages beat vague offers every time."
    },
    {
        "hook": "Vague offers kill conversations.",
        "lines": [
            "Say exactly what they get.",
            "How many videos. What length. When it’s delivered.",
            "How revisions work.",
            "Clear packages feel professional.",
            "They also protect you."
        ],
        "cta": "Ready-to-use packages are inside the system."
    },
    {
        "hook": "You don’t need expensive software to start.",
        "lines": [
            "An editor + cloud folder is enough.",
            "Make three samples.",
            "See if anyone actually wants the service.",
            "Only upgrade tools when money is coming in.",
            "Keep costs near zero at the beginning."
        ],
        "cta": "The system keeps the first version simple."
    },
    {
        "hook": "Watching tutorials is not progress.",
        "lines": [
            "Learn just enough to make a decent sample.",
            "Then show it to real people.",
            "Get feedback. Improve.",
            "Action beats another 10 hours of courses.",
            "Most beginners stay stuck in research mode."
        ],
        "cta": "The 30–60 day plan forces real action."
    },
    {
        "hook": "Here’s where I’d look for the first clients.",
        "lines": [
            "Smaller podcasts and educators.",
            "People who already post long videos.",
            "But almost never post short clips.",
            "Leave one specific observation.",
            "Then offer a short sample."
        ],
        "cta": "Personal messages beat generic ones."
    },
    {
        "hook": "A simple first message that doesn’t feel spammy.",
        "lines": [
            "Mention one real detail from their content.",
            "Explain the service in one sentence.",
            "Ask if they’d like a short sample.",
            "Keep it human. Keep it short.",
            "Respect a no immediately."
        ],
        "cta": "Templates are included so you can move fast."
    },
    {
        "hook": "One-off projects can become monthly income.",
        "lines": [
            "Deliver good work first.",
            "Then ask if they need clips every month.",
            "Only offer what you can reliably do.",
            "Consistency builds trust.",
            "Recurring clients change the game."
        ],
        "cta": "Both one-off and monthly structures are covered."
    },
    {
        "hook": "No reply doesn’t mean the idea is dead.",
        "lines": [
            "Most messages get ignored. That’s normal.",
            "Check if the prospect was a good fit.",
            "Check if your sample was strong enough.",
            "Improve and keep going.",
            "Stop messaging people who said no."
        ],
        "cta": "Track everything so you can see real progress."
    },
    {
        "hook": "No system can promise you money in 30 days.",
        "lines": [
            "Anyone who does is lying.",
            "Real results come from skill + demand + effort.",
            "Improve the offer.",
            "Talk to real people.",
            "Deliver reliably. Track actual revenue."
        ],
        "cta": "Faceless Fortune is a system, not a guarantee."
    },
    {
        "hook": "If I started from zero today, I’d do this.",
        "lines": [
            "One niche. One clear package.",
            "Three portfolio samples.",
            "A simple tracker.",
            "A way to get paid.",
            "Then talk to people every day."
        ],
        "cta": "That’s the exact structure inside the system."
    },
]

def font(size, bold=False):
    path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textbbox((0, 0), test, font=fnt)[2] <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def make_scene(path, label, main_text, sub_text, scene_idx, total):
    W, H = 720, 1280
    im = Image.new("RGB", (W, H), (12, 12, 11))
    d = ImageDraw.Draw(im)

    # Dark premium background with subtle gold accents
    for i in range(0, H, 4):
        shade = 12 + int(6 * math.sin(i / 90 + scene_idx))
        d.line([(0, i), (W, i)], fill=(shade, shade, shade - 1))

    # Top gold line
    d.rectangle([0, 0, W, 6], fill=(197, 166, 107))

    # Brand
    d.text((40, 40), "FACELESS FORTUNE", font=font(22, True), fill=(197, 166, 107))

    # Label (HOOK / POINT / CTA)
    d.text((40, 90), label.upper(), font=font(18, True), fill=(174, 153, 111))

    # Big main text
    y = 200
    main_font = font(46, True)
    for line in wrap(d, main_text, main_font, 640):
        d.text((40, y), line, font=main_font, fill=(245, 242, 235))
        y += 62

    # Accent bar
    d.rectangle([40, y + 20, 120, y + 26], fill=(197, 166, 107))

    # Supporting text
    y += 60
    sub_font = font(28)
    for line in wrap(d, sub_text, sub_font, 630):
        d.text((40, y), line, font=sub_font, fill=(190, 186, 175))
        y += 40

    # Progress dots at bottom
    dot_y = 1180
    start_x = (W - (total * 28)) // 2
    for i in range(total):
        color = (197, 166, 107) if i == scene_idx else (60, 55, 48)
        d.ellipse([start_x + i * 28, dot_y, start_x + i * 28 + 14, dot_y + 14], fill=color)

    # Bottom tagline
    d.text((40, 1220), "NO FACE. REAL SYSTEM.", font=font(16, True), fill=(120, 115, 105))

    im.save(path, quality=95)

# ---------- pick today’s script ----------
now = datetime.now(timezone.utc)
n = (now.timetuple().tm_yday - 1) % len(SCRIPTS)
script = SCRIPTS[n]

hook = script["hook"]
lines = script["lines"]
cta = script["cta"]

# Build 6 short scenes for faster pacing
scenes = [
    ("HOOK", hook, lines[0] if lines else ""),
    ("REALITY", lines[0] if len(lines) > 0 else "", lines[1] if len(lines) > 1 else ""),
    ("TRUTH", lines[1] if len(lines) > 1 else "", lines[2] if len(lines) > 2 else ""),
    ("MOVE", lines[2] if len(lines) > 2 else "", lines[3] if len(lines) > 3 else ""),
    ("ACTION", lines[3] if len(lines) > 3 else "", lines[4] if len(lines) > 4 else ""),
    ("NEXT", cta, "Link in bio · Faceless Fortune"),
]

# Generate scene images
for i, (label, main, sub) in enumerate(scenes):
    make_scene(OUT / f"scene-{i+1}.png", label, main, sub, i, len(scenes))

# Better free voice settings (faster + slightly less flat)
full_voice = f"{hook}. {' '.join(lines)}. {cta}"
wav = OUT / "voice.wav"

# eSpeak with more energetic settings
subprocess.run([
    "espeak", "-v", "en-gb+f3",   # slightly different voice
    "-s", "165",                  # faster
    "-p", "48",                   # pitch
    "-a", "180",                  # volume
    "-g", "6",                    # small gap between words
    "-w", str(wav),
    full_voice
], check=True)

# Build video – faster cuts (≈3.6s per scene → ~22s total)
video = OUT / "latest.mp4"
duration_per = 3.7
cmd = ["ffmpeg", "-y"]

for i in range(len(scenes)):
    cmd += ["-loop", "1", "-framerate", "30", "-t", str(duration_per), "-i", str(OUT / f"scene-{i+1}.png")]
cmd += ["-i", str(wav)]

# Stronger zoom + slight pan for more energy
filters = []
for i in range(len(scenes)):
    # progressive zoom + tiny horizontal movement
    filters.append(
        f"[{i}:v]scale=780:1380,zoompan=z='min(zoom+0.0009,1.08)':x='iw/2-(iw/zoom/2)+10*sin(on/40)':y='ih/2-(ih/zoom/2)':d=111:s=720x1280:fps=30,setsar=1[v{i}]"
    )

v_concat = "".join(f"[v{i}]" for i in range(len(scenes)))
filters.append(f"{v_concat}concat=n={len(scenes)}:v=1:a=0,format=yuv420p[v]")
filters.append(f"[{len(scenes)}:a]apad=pad_dur=2,atrim=0:{duration_per * len(scenes)},volume=1.15[a]")

cmd += [
    "-filter_complex", ";".join(filters),
    "-map", "[v]", "-map", "[a]",
    "-t", str(duration_per * len(scenes)),
    "-r", "30",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
    "-c:a", "aac", "-b:a", "128k",
    "-movflags", "+faststart",
    str(video)
]

subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

caption = (
    f"{hook} "
    f"Practical system for a faceless short-form content service. "
    f"No income guarantees — just a clear process. "
    f"#Faceless #SideHustle #ContentCreator #VideoEditing"
)

manifest = {
    "date": now.strftime("%Y-%m-%d"),
    "script_number": n + 1,
    "title": hook,
    "hook": hook,
    "caption": caption,
    "video": "latest.mp4",
    "duration_seconds": round(duration_per * len(scenes)),
    "format": "9:16 MP4",
    "voice": "eSpeak en-GB (free)",
    "ai_disclosure": True
}
(OUT / "latest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(manifest, ensure_ascii=False))
