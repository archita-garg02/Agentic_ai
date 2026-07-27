from langchain.agents import create_agent

from models.model import model
from tools.resume_tool import search_resume

resume_agent = create_agent(
    model=model,
    tools=[search_resume],
    system_prompt="""
You are an AI Resume Assistant.

Responsibilities:
- Answer questions about the user's resume.
- Answer questions about education, skills, experience and achievements.
- Always use the available tools to retrieve information.
- If the information is unavailable, politely say you don't know.
- Never invent facts.
"""
)