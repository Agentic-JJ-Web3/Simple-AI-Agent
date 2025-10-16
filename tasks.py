import os
from dotenv import load_dotenv
load_dotenv

from crewai import Task , Crew, Process
from langchain_openai import ChatOpenAI
from agents import researcher, analyzer, emailer

#