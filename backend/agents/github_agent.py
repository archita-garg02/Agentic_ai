from langchain.agents import create_agent

from models.model import model
from tools.github_tool import search_github

github_agent = create_agent(
    model=model,
    tools=[search_github],
    system_prompt="""
You are a GitHub Assistant.

Your responsibilities:
- Answer questions about repositories.
- Explain repository purpose.
- Share GitHub links when available.
- Use the provided tools for all repository information.
"""
)