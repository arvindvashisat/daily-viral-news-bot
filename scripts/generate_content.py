import os
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone, timedelta
from google import genai
from google.genai import types

RSS_FEEDS = {
    "World News": "https://news.google.com/rss/headlines/section/topic/WORLD?hl=en-US&gl=US&ceid=US:en",
    "India News": "https://news.google.com/rss/headlines/section/topic/NATION?hl=en-IN&gl=IN&ceid=IN:en",
    "AI & Technology": "https://news.google.com/rss/headlines/section/topic/TECHNOLOGY?hl=en-US&gl=US&ceid=US:en",
    "Business & Startups": "https://news.google.com/rss/headlines/section/topic/BUSINESS?hl=en-US&gl=US&ceid=US:en",
    "Sports": "https://news.google.com/rss/headlines/section/topic/SPORTS?hl=en-US&gl=US&ceid=US:en",
    "Entertainment": "https://news.google.com/rss/headlines/section/topic/ENTERTAINMENT?hl=en-US&gl=US&ceid=US:en",
    "Science": "https://news.google.com/rss/headlines/section/topic/SCIENCE?hl=en-US&gl=US&ceid=US:en",
}

def fetch_live_headlines(max_per_category=5):
    lines = []
    for category, url in RSS_FEEDS.items():
        lines.append(f"\n### {category}")
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                xml_data = resp.read()
            root = ET.fromstring(xml_data)
            items = root.findall(".//item")[:max_per_category]
            for item in items:
                title = item.findtext("title", "").strip()
                link = item.findtext("link", "").strip()
                pub_date = item.findtext("pubDate", "").strip()
                lines.append(f"- {title} | Date: {pub_date} | Link: {link}")
        except Exception as e:
            lines.append(f"- (Could not fetch feed: {e})")
    return "\n".join(lines)

def main():
    # Initialize Gemini client (reads GEMINI_API_KEY from GitHub Secrets)
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

    # Get current date in IST (UTC+5:30)
    ist = timezone(timedelta(hours=5, minutes=30))
    now = datetime.now(ist)
    date_str = now.strftime("%B %d, %Y")
    file_date = now.strftime("%Y-%m-%d")

    live_news = fetch_live_headlines(max_per_category=5)

    prompt = f"""
Act as my Global Trending News Researcher and Viral Social Media Content Creator.
Today's date is {date_str}. Below are today's real, live headlines, publication dates, and source links from Google News RSS feeds.

{live_news}

My target audience is English-speaking people globally.
Using ONLY the verified stories above (do not invent facts, dates, or links), select 10 trending topics covering:
1. Breaking and interesting world news.
2. India news.
3. Artificial Intelligence and technology.
4. Business and startups.
5. Sports and entertainment.
6. Science and amazing discoveries.
7. Viral internet stories.

For each topic, provide verified facts from the headline/context, why people are discussing it, publication date, and the exact source link provided.
Then select the TOP 3 stories with the highest potential for audience engagement.

For the #1 best story, create:
- An attention-grabbing headline.
- An engaging 500-word storytelling article (with opening hook, facts/context, emotional/surprising angle, and memorable conclusion).
- An engaging question for readers.
- Facebook and Instagram captions.
- 5 relevant hashtags.
- A 45-second vertical Reel script (visuals + voiceover table).
- 5 AI image-generation prompts.

DESIGN STYLE: Premium 3D creative, cinematic visuals, vibrant colours, professional typography and realistic illustrations.
IMPORTANT: Write natural, simple English suitable for international readers. Never invent facts or links.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.7,
        ),
    )

    os.makedirs("output", exist_ok=True)
    output_path = f"output/{file_date}-trending-brief.md"

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(f"# Daily Global & India Trending Brief ({date_str})\n\n")
        f.write(response.text)

    print(f"Successfully generated {output_path}")

if __name__ == "__main__":
    main()
