import os
from datetime import datetime, timezone, timedelta
from google import genai
from google.genai import types

def main():
    # Initialize Gemini client (reads GEMINI_API_KEY from GitHub Secrets)
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

    # Get current date in IST (UTC+5:30)
    ist = timezone(timedelta(hours=5, minutes=30))
    now = datetime.now(ist)
    date_str = now.strftime("%B %d, %Y")
    file_date = now.strftime("%Y-%m-%d")

    prompt = f"""
Act as my Global Trending News Researcher and Viral Social Media Content Creator.
Today's date is {date_str}. Research the top trending topics from India and around the world from the last 24 hours.
My target audience is English-speaking people globally.

Find 10 trending topics covering:
1. Breaking and interesting world news.
2. India news.
3. Artificial Intelligence and technology.
4. Business and startups.
5. Sports and entertainment.
6. Science and amazing discoveries.
7. Viral internet stories.

For each topic, provide verified facts, background, source links with publication dates, and why people are discussing it.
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
IMPORTANT: Write natural, simple English suitable for international readers. Verify current information using Google Search, avoid misinformation, and never invent facts.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            tools=[{"google_search": {}}],  # Enables live web verification
            temperature=0.7,
        ),
    )

    # Ensure output directory exists
    os.makedirs("output", exist_ok=True)
    output_path = f"output/{file_date}-trending-brief.md"

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(f"# Daily Global & India Trending Brief ({date_str})\n\n")
        f.write(response.text)

    print(f"Successfully generated {output_path}")

if __name__ == "__main__":
    main()
