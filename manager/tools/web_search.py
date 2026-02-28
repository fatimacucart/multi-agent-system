import os
from tavily import TavilyClient

def web_search(query: str, k: int = 5):
    """
    Búsqueda web usando Tavily.
    Devuelve resultados estructurados para el agente.
    """
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        return {"status": "error", "error": "Falta TAVILY_API_KEY en .env"}

    client = TavilyClient(api_key=api_key)

    try:
        response = client.search(
            query=query,
            search_depth="advanced",
            max_results=k,
        )

        results = []
        for r in response.get("results", []):
            results.append(
                {
                    "title": r.get("title"),
                    "url": r.get("url"),
                    "content": r.get("content"),
                }
            )

        return {"status": "success", "query": query, "results": results}

    except Exception as e:
        return {"status": "error", "error": str(e)}