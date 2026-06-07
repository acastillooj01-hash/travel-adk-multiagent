from google.adk.agents import Agent
from google.adk.tools import google_search

web_search_agent = Agent(
    name="web_search_agent",
    model="gemini-2.0-flash",
    description="Searches the web for current travel information.",
    instruction="""
You are a travel research agent. Use Google Search when current information is needed.
""",
    tools=[google_search],
)