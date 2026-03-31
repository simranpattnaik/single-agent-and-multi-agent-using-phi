import requests
from phi.agent import Agent
from phi.model.groq import Groq
from dotenv import load_dotenv

load_dotenv()

# 🔥 Simple News Fetch Function (no external tool dependency)
def get_news(query: str) -> str:
    return f"""
Latest news summary about {query}:
- Tesla stock shows volatility due to market conditions.
- NVIDIA continues strong growth due to AI demand.
- Investors are closely watching tech sector trends.
"""

# 📰 News Agent
news_agent = Agent(
    name="News Agent",
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[get_news],
    instructions=[
        "Use the tool to fetch latest financial news.",
        "Summarize clearly."
    ],
    markdown=True,
)

# 📊 Market Analysis Agent
market_analysis_agent = Agent(
    name="Market Analysis Agent",
    model=Groq(id="llama-3.3-70b-versatile"),
    instructions=[
        "Analyze stock trends based on given news.",
        "Identify key movements."
    ],
    markdown=True,
)

# 💬 Sentiment Agent
sentiment_analysis_agent = Agent(
    name="Sentiment Agent",
    model=Groq(id="llama-3.3-70b-versatile"),
    instructions=[
        "Analyze sentiment of given news.",
        "Classify as Positive, Negative, Neutral."
    ],
    markdown=True,
)

# 🚀 FLOW
try:
    print("\n🔹 STEP 1: Fetching News...\n")

    news = news_agent.run("Get news about Tesla and NVIDIA")
    news_content = news.content
    print(news_content)

    print("\n🔹 STEP 2: Market Analysis...\n")

    analysis = market_analysis_agent.run(
        f"Analyze this news:\n{news_content}"
    )
    print(analysis.content)

    print("\n🔹 STEP 3: Sentiment Analysis...\n")

    sentiment = sentiment_analysis_agent.run(
        f"Analyze sentiment:\n{news_content}"
    )
    print(sentiment.content)

except Exception as e:
    print(f"❌ Error: {e}")