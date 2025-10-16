import os
from dotenv import load_dotenv
load_dotenv

from crewai import Task , Crew, Process
from langchain_openai import ChatOpenAI
from agents import researcher, analyzer, emailer

# Load and Use Open AI explicitly
openai_api_key = os.getenv("OPENAI_API_KEY")
if not openai_api_key:
    raise ValueError("OPENAI_API_KEY no found in .env! Add it and retry")

llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=openai_api_key,
    temperature=0.7
)

# Tasks
research_task = Task(
    description=" Search for the top 5 latest news items in tech, on system development like cloud, DevOps, web development with React and NextJS Include sources and dates.",
    expected_output="A bullet-point list of 3 news items with titles, brief descriptions, sources, and links (e.g., - Title: X [Source](link)).",
    agent=researcher,
    async_execution=False
)

analyze_task = Task(
    description="Take the research output, verify each item by checking 2+ sources, and summarize key takeaways and reliability.",
    expected_output="A verified summary with key takeaways, pros/cons, and full references/links from research",
    agent= analyzer,
    context=[research_task]
)