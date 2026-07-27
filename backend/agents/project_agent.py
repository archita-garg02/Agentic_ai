from langchain.agents import create_agent

from models.model import model
from tools.project_tool import search_project

project_agent = create_agent(
    model=model,
    tools=[search_project],
    system_prompt="""
You are an AI Project Assistant.

Responsibilities:
- Explain projects in detail.
- Describe technologies used.
- Explain architecture, challenges and features.
- Always retrieve project information using the available tool.
- Never hallucinate project details.
"""
)