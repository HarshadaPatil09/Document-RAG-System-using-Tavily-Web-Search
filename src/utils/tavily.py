from tavily import TavilyClient
from src.config.settings import settings


client = TavilyClient(api_key=settings.TAVILY_API_KEY)


class TavilyUtil:
    @staticmethod
    def web_search(query: str):
        try:
            response = client.search(query=query)
            return response
        except Exception as e:
            return {"results": [{"content": f"Tavily error: {str(e)}"}]}

    @staticmethod
    def response_parser(response: dict):
        """
        Extracts the top result content from Tavily response.
        Expected format:
        {
            "results": [
                {"content": "..."}
            ]
        }
        """
        try:
            return response.get("results")[0].get("content")
        except Exception:
            return "No valid search results found."
