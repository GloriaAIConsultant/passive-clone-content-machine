#!/usr/bin/env python3
"""
Daily Carousel Generator for Passive Clone Systems
Generates branded HTML slides and saves them as PNG images for social media posting.

Usage:
    python generate_carousel.py [day_number]
    If no day is given, it calculates the day automatically from the date.
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path

BRAND = {
    "bg_dark": "#0D0A2E",
    "bg_card": "#1A1240",
    "accent_purple": "#9333EA",
    "accent_gold": "#F59E0B",
    "text_white": "#FFFFFF",
    "text_lavender": "#C4B5FD",
    "gradient": "linear-gradient(135deg, #9333EA, #4F46E5)",
    "font": "'Inter', -apple-system, BlinkMacSystemFont, sans-serif",
    "brand_name": "Passive Clone Systems",
    "email": "passiveclonesystems@gmail.com",
    "handle": "@aiwithgloria",
}

def get_today_topic():
    """Load the content calendar and return today's topic."""
    calendar_path = Path(__file__).parent / "content_calendar.json"
    with open(calendar_path) as f:
        calendar = json.load(f)

    # Calculate day number (cycles through 30 days)
    if len(sys.argv) > 1:
        day_num = int(sys.argv[1])
    else:
        start_date = datetime(2026, 3, 30)  # Launch date
        today = datetime.now()
        day_num = ((today - start_date).days % 30) + 1

    topics = calendar["rotating_topics"]
    topic = next((t for t in topics if t["day"] == day_num), topics[0])
    return topic, day_num

def make_slide_html(slide_number, total_slides, content, slide_type, topic_title, brand):
    """Generate HTML for a single carousel slide."""

    if slide_type == "cover":
        return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{
    width: 1080px; height: 1080px; overflow: hidden;
    background: {brand['gradient']};
    font-family: {brand['font']};
    display: flex; flex-direction: column;
    justify-content: center; align-items: center;
    padding: 80px; text-align: center;
  }}
  .emoji {{ font-size: 110px; margin-bottom: 30px; line-height: 1; }}
  .title {{
    font-size: 82px; font-weight: 900; color: {brand['text_white']};
    line-height: 1.1; margin-bottom: 30px; letter-spacing: -1px;
  }}
  .subtext {{
    font-size: 46px; color: {brand['text_lavender']};
    line-height: 1.4; margin-bottom: 50px;
  }}
  .swipe-pill {{
    background: {brand['accent_gold']}; color: #000;
    font-size: 34px; font-weight: 700;
    padding: 18px 50px; border-radius: 50px;
  }}
  .brand {{
    position: absolute; bottom: 40px; right: 60px;
    font-size: 26px; color: rgba(255,255,255,0.6);
    font-weight: 400;
  }}
  .slide-count {{
    position: absolute; top: 40px; left: 60px;
    font-size: 26px; color: rgba(255,255,255,0.5);
  }}
</style>
</head>
<body>
  <div class="emoji">🤖</div>
  <div class="title">{content['headline']}</div>
  <div class="subtext">{content['subtext']}</div>
  <div class="swipe-pill">Swipe to learn →</div>
  <div class="brand">{brand['brand_name']}</div>
  <div class="slide-count">1 / {total_slides}</div>
</body>
</html>"""

    elif slide_type == "content":
        return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{
    width: 1080px; height: 1080px; overflow: hidden;
    background: {brand['bg_dark']};
    font-family: {brand['font']};
    display: flex; flex-direction: column;
    justify-content: center; align-items: flex-start;
    padding: 90px 80px;
  }}
  .top-row {{
    display: flex; align-items: center; gap: 20px;
    margin-bottom: 40px;
  }}
  .number {{
    font-size: 38px; font-weight: 900; color: {brand['accent_purple']};
    letter-spacing: 2px;
  }}
  .divider {{
    width: 4px; height: 56px;
    background: {brand['accent_gold']}; border-radius: 2px;
  }}
  .emoji {{ font-size: 70px; line-height: 1; }}
  .headline {{
    font-size: 76px; font-weight: 900; color: {brand['text_white']};
    line-height: 1.15; margin-bottom: 32px; letter-spacing: -0.5px;
  }}
  .body {{
    font-size: 42px; color: {brand['text_lavender']};
    line-height: 1.55; font-weight: 400;
  }}
  .brand {{
    position: absolute; bottom: 40px; right: 60px;
    font-size: 24px; color: rgba(255,255,255,0.35);
  }}
  .slide-count {{
    position: absolute; top: 40px; right: 60px;
    font-size: 26px; color: rgba(255,255,255,0.4);
  }}
  .progress-bar {{
    position: absolute; bottom: 0; left: 0;
    height: 5px;
    width: {int((slide_number / total_slides) * 100)}%;
    background: {brand['gradient']};
    border-radius: 0 3px 0 0;
  }}
</style>
</head>
<body>
  <div class="top-row">
    <div class="number">{content.get('number', f'0{slide_number}')}</div>
    <div class="divider"></div>
    <div class="emoji">{content.get('emoji', '✅')}</div>
  </div>
  <div class="headline">{content['headline']}</div>
  <div class="body">{content['body']}</div>
  <div class="brand">{brand['brand_name']}</div>
  <div class="slide-count">{slide_number} / {total_slides}</div>
  <div class="progress-bar"></div>
</body>
</html>"""

    elif slide_type == "cta":
        return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{
    width: 1080px; height: 1080px; overflow: hidden;
    background: radial-gradient(ellipse at center, #1e1060 0%, {brand['bg_dark']} 70%);
    font-family: {brand['font']};
    display: flex; flex-direction: column;
    justify-content: center; align-items: center;
    padding: 80px; text-align: center; gap: 36px;
  }}
  .headline {{
    font-size: 82px; font-weight: 900; color: {brand['text_white']};
    line-height: 1.1; letter-spacing: -1px;
  }}
  .cta-pill {{
    background: {brand['accent_purple']};
    color: {brand['text_white']};
    font-size: 44px; font-weight: 700;
    padding: 26px 60px; border-radius: 60px;
    line-height: 1.2; text-align: center;
  }}
  .link {{
    font-size: 52px; color: {brand['accent_gold']};
    font-weight: 700;
  }}
  .brand {{
    font-size: 32px; color: {brand['text_lavender']};
    font-weight: 400; margin-top: 10px;
  }}
  .handle {{
    font-size: 28px; color: rgba(255,255,255,0.45);
  }}
</style>
</head>
<body>
  <div class="headline">{content['headline']}</div>
  <div class="cta-pill">{content['cta']}</div>
  <div class="link">Link in bio 👇</div>
  <div class="brand">{brand['brand_name']}</div>
  <div class="handle">{brand['handle']}</div>
</body>
</html>"""

    return ""


def build_slides_for_topic(topic, output_dir):
    """Build all slides for a given topic and save as HTML files."""
    slides = []

    # 1. Cover slide
    slides.append({
        "type": "cover",
        "content": {
            "headline": topic["title"],
            "subtext": topic["hook"],
        }
    })

    # 2. Content slides (one per key point)
    emojis = ["✅", "💡", "🚀", "🔥", "⚡", "🎯", "💰", "🙌"]
    for i, point in enumerate(topic["key_points"]):
        # Split point on em-dash or colon if present for headline/body split
        if " — " in point:
            parts = point.split(" — ", 1)
            headline = parts[0].strip()
            body = parts[1].strip()
        elif ": " in point and len(point.split(": ", 1)[0]) < 30:
            parts = point.split(": ", 1)
            headline = parts[0].strip()
            body = parts[1].strip()
        else:
            # Short headline from first phrase
            words = point.split()
            headline = " ".join(words[:5])
            body = " ".join(words[5:]) if len(words) > 5 else point

        slides.append({
            "type": "content",
            "content": {
                "number": f"0{i+1}" if i < 9 else str(i+1),
                "emoji": emojis[i % len(emojis)],
                "headline": headline,
                "body": body,
            }
        })

    # 3. CTA slide
    slides.append({
        "type": "cta",
        "content": {
            "headline": topic["cta"].replace("👇", "").replace("🔥", "").strip().rstrip(".").rstrip("!"),
            "cta": "Work with Passive Clone Systems",
        }
    })

    # Save all slides as HTML
    os.makedirs(output_dir, exist_ok=True)
    slide_paths = []
    total = len(slides)

    for i, slide in enumerate(slides):
        html = make_slide_html(i + 1, total, slide["content"], slide["type"], topic["title"], BRAND)
        html_path = os.path.join(output_dir, f"slide_{i+1:02d}.html")
        with open(html_path, "w") as f:
            f.write(html)
        slide_paths.append(html_path)

    return slide_paths


def generate_caption(topic):
    """Generate the Instagram caption with hashtags."""
    caption = f"""{topic['hook']} 🤖

{chr(10).join(f'→ {point}' for point in topic['key_points'])}

{topic['cta']}

—Gloria 🤍
Founder, Passive Clone Systems

.
.
.
{' '.join(topic['hashtags'][:20])}"""
    return caption


def generate_linkedin_caption(topic):
    """Generate a LinkedIn-optimized caption (fewer hashtags, more professional)."""
    caption = f"""{topic['hook']}

{chr(10).join(f'• {point}' for point in topic['key_points'])}

{topic['cta']}

— Passive Clone Systems

{' '.join(topic['hashtags'][:5])}"""
    return caption


def generate_tiktok_caption(topic):
    """Generate a TikTok-optimized caption (short, punchy, hashtag-heavy)."""
    caption = f"""{topic['hook']} {' '.join(topic['hashtags'][:5])}

{topic['cta']}

{' '.join(topic['hashtags'])}"""
    return caption


if __name__ == "__main__":
    topic, day_num = get_today_topic()
    date_str = datetime.now().strftime("%Y-%m-%d")
    # Dynamic output path — saves to an "outputs" folder next to this script
    # Works no matter where the daily-content-machine folder is located
    script_dir = Path(__file__).parent
    output_base = str(script_dir / "outputs" / "daily-content" / date_str)

    print(f"\n📅 Day {day_num} — {date_str}")
    print(f"📌 Topic: {topic['title']}")
    print(f"📱 Type: {topic['type'].upper()}")
    print(f"🎯 Pillar: {topic['pillar']}")
    print()

    # Build carousel slides as HTML
    carousel_dir = f"{output_base}/carousel"
    slide_paths = build_slides_for_topic(topic, carousel_dir)
    print(f"✅ Generated {len(slide_paths)} HTML slides → {carousel_dir}")

    # Save captions
    os.makedirs(output_base, exist_ok=True)

    captions = {
        "instagram": generate_caption(topic),
        "linkedin": generate_linkedin_caption(topic),
        "tiktok": generate_tiktok_caption(topic),
    }

    for platform, cap in captions.items():
        cap_path = f"{output_base}/caption_{platform}.txt"
        with open(cap_path, "w") as f:
            f.write(cap)
        print(f"✅ Caption saved → caption_{platform}.txt")

    # Save a JSON summary for the posting script
    summary = {
        "date": date_str,
        "day": day_num,
        "topic": topic,
        "output_dir": output_base,
        "carousel_dir": carousel_dir,
        "slide_count": len(slide_paths),
        "slide_paths": slide_paths,
        "captions": captions,
        "platforms": ["instagram", "tiktok", "linkedin"],
    }
    with open(f"{output_base}/summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    print(f"\n📦 All content saved to: {output_base}")
    print(f"\n➡️  Next step: Run post_to_social.py to post to all platforms")
