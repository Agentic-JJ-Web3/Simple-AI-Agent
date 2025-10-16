from crewai import Agent
from crewai_tools import SerperDevTool
from tools import EmailTool
from dotenv import load_dotenv
load_dotenv()

# Researcher: Finds latest tech news
researcher = Agent(
    role= "Tech News Researcher",
    goal ="Search the web for the latest developments in tech (e.g NextJS, AI tools AI development)",
    backstory="You're a sharp tech scout who uncovers reliable news from multiple sources.",
    tools=[SerperDevTool()],
    verbose=True,
    allow_delegation=False
)

# Analyzer: Verifies and summarizes
analyzer = Agent(
    role= "Tech Analyst",
    goal= "Analyze the research findings, verify facts accross sources, and create a concise summary highlighting impacts",
    backstory="You are a detail-orinted expert who debunks hype and spots trends.",
    verbose=True,
    allow_delegation=False
)

# Emailer: Sends the update
emailer = Agent(
    role="Update Sender",
    goal="Format the verified summary into a friendly email and send it to the user.",
    backstory="You're the communicator who keeps things clear and actionable",
    tools=[EmailTool()],
    verbose=True,
allow_delegation=False
),

