from phi.agent import Agent
from phi.model.google import Gemini
from dotenv import load_dotenv

load_dotenv()

# 🔥 Custom tool (no external dependency)
def cricket_data_tool(query: str) -> str:
    return f"""
Live Match Update (India vs South Africa):
- Score: India 178/5 (19 overs)
- Top Performer: Virat Kohli - 72 runs
- Match Situation: India in strong position

Tilak Verma Recent Performance:
- Last 5 Matches: 45, 67, 23, 89, 54
- Average: 55.6
- Strike Rate: 145+

Latest Cricket News:
- IPL 2026 gaining massive attention
- Young players dominating this season
- South Africa preparing strong squad
"""

# ✅ Live Match Agent
match_agent = Agent(
    name="Live Match Agent",
    model=Gemini(id="gemini-2.5-flash"),
    tools=[cricket_data_tool],
    instructions=[
        "Use the tool to fetch live cricket match data.",
        "Summarize match score and key players in table format."
    ],
    markdown=True,
)

# ✅ Player Stats Agent
player_agent = Agent(
    name="Player Stats Agent",
    model=Gemini(id="gemini-2.5-flash"),
    tools=[cricket_data_tool],
    instructions=[
        "Use the tool to fetch player stats.",
        "Present batting and performance clearly."
    ],
    markdown=True,
)

# ✅ News Agent
news_agent = Agent(
    name="Cricket News Agent",
    model=Gemini(id="gemini-2.5-flash"),
    tools=[cricket_data_tool],
    instructions=[
        "Use the tool to fetch cricket news.",
        "Summarize headlines clearly."
    ],
    markdown=True,
)

# ✅ Cricket Team Agent
cricket_team = Agent(
    name="Cricket Analysis Team",
    model=Gemini(id="gemini-2.5-flash"),
    team=[match_agent, player_agent, news_agent],
    instructions=[
        "Step 1: Get match details",
        "Step 2: Get player stats",
        "Step 3: Get news",
        "Combine everything into a structured markdown table"
    ],
    markdown=True,
)

# 🚀 RUN
response = cricket_team.run(
    "Get India vs South Africa match score, Tilak Verma performance, and latest cricket news."
)

print(response.content)