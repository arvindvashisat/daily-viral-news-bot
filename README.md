# Daily Global Trending News Bot

Automated GitHub Actions workflow that researches the top 10 daily trending topics from India and around the world using the Gemini API (with Google Search grounding) and generates a complete viral social media content package every morning at 8:00 AM IST.

## Setup Instructions

1. Upload these files to a new GitHub repository.
2. Get a free API key from [Google AI Studio](https://aistudio.google.com).
3. In your GitHub repository, go to **Settings → Secrets and variables → Actions → New repository secret**.
4. Add a secret named `GEMINI_API_KEY` with your API key as the value.
5. Go to the **Actions** tab, select **Daily Global Trending News Bot**, and click **Run workflow** to test it immediately.
