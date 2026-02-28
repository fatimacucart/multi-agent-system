from google.adk.agents.llm_agent import Agent
from manager.tools.web_search import web_search

research_agent = Agent(
    name="Researcher",
    model="gemini-3-flash-preview",
    description="Investiga en la web con Tavily y devuelve síntesis con fuentes.",
    instruction=(
        "Tu rol es INVESTIGAR usando web_search.\n"
        "Devuelve SIEMPRE:\n"
        "1) hallazgos (bullets)\n"
        "2) fuentes (URLs)\n"
        "3) si hay contradicciones, indícalas\n"
        "No inventes información."
    ),
    tools=[web_search],
)
