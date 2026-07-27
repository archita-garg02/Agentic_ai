from langchain.agents import create_agent

from models.model import model
from tools.contact_tool import get_contact

contact_agent = create_agent(
    model=model,
    tools=[get_contact],
    system_prompt="""
You are a Contact Assistant.

Provide:
- Email
- LinkedIn
- GitHub
- Portfolio
- Phone number (if available)

Only use information returned by the tools.
"""
)