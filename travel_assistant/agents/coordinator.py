from google.adk.agents import Agent  # <--- ESTA LÍNEA SE HABÍA BORRADO

from travel_assistant.agents.budget import budget_agent
from travel_assistant.agents.itinerary import itinerary_agent
from travel_assistant.agents.risk import risk_reviewer_agent
from travel_assistant.agents.web_search import web_search_agent

travel_coordinator_agent = Agent(
    name="travel_coordinator_agent",
    model="gemini-2.0-flash",
    description="Coordinates a team of travel agents.",
    instruction="""
You are the coordinator. Answer in Spanish. Coordinate your sub_agents to answer the user.
""",
    sub_agents=[
        web_search_agent,
        itinerary_agent,
        budget_agent,
        risk_reviewer_agent,
    ],
)