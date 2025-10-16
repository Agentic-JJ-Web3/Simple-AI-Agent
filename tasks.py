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
