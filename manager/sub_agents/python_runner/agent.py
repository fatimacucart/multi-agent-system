from google.adk.agents.llm_agent import Agent
from manager.tools.run_python import run_python

python_agent = Agent(
    name="PythonRunner",
    model="gemini-3-flash-preview",
    description="Ejecuta Python para cálculos/validación y devuelve resultados.",
    instruction=(
        "Tu rol es EJECUTAR Python usando run_python.\n"
        "Antes de ejecutar, explica en 1 línea qué vas a hacer.\n"
        "Después, devuelve el resultado de stdout de forma limpia.\n"
        "Si hay error, devuelve stderr y cómo corregirlo."
    ),
    tools=[run_python],
)