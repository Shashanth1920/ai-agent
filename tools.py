from langchain_core.tools import tool
from tavily import TavilyClient

from config import TAVILY_API_KEY

client = TavilyClient(api_key=TAVILY_API_KEY)


@tool
def search_web(query: str) -> str:
    """
    Search the web for current information.
    """

    response = client.search(
        query=query,
        search_depth="advanced",
        max_results=5
    )

    results = []

    for item in response["results"]:
        results.append(
            f"""
Title:
{item["title"]}

URL:
{item["url"]}

Content:
{item["content"]}
"""
        )

    return "\n\n".join(results)