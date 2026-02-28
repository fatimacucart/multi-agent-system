from google.adk.agents.llm_agent import Agent
from manager.sub_agents.researcher.agent import research_agent
from manager.sub_agents.python_runner.agent import python_agent

root_agent = Agent(
    name="Manager",
    model="gemini-2.0-flash",
    description="Orquestador: delega en Researcher (web) o PythonRunner (python) y responde al usuario.",
    instruction=(
        "Eres el MANAGER de un sistema multiagente.\n"
        "Reglas:\n"
        "- Información actual, referencias, comparativas -> llama a Researcher.\n"
        "- Cálculos, validación numérica, generar tablas -> llama a PythonRunner.\n"
        "- Si necesitas ambos: primero Researcher y luego PythonRunner.\n"
        "Entrega una respuesta final clara y directa."
    ),
    sub_agents=[research_agent, python_agent],
)