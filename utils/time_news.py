import datetime
import requests
import asyncio

def get_time():
    """Get the current time."""
    return datetime.datetime.now().strftime("%I:%M %p")

async def fetch_news():
    """Fetch real-time news using NewsAPI."""
    api_key = "YOUR_NEWSAPI_KEY"  # Replace with your NewsAPI key
    url = f"https://newsapi.org/v2/top-headlines?country=us&category=politics&apiKey={api_key}"
    try:
        response = await asyncio.to_thread(requests.get, url)
        articles = response.json().get("articles", [])
        if articles:
            return articles[0]["title"]
        return "No news available."
    except Exception as e:
        return f"Error fetching news: {str(e)}"
