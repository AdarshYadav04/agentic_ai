import warnings
from langchain.tools import tool
from dotenv import load_dotenv
import os

# Suppress the shadowing warnings from langchain_tavily
warnings.filterwarnings("ignore", category=UserWarning, module="langchain_tavily")

from langchain_tavily import TavilySearch

load_dotenv()
tavily_api_key = os.getenv("TAVILY_API_KEY")


# Initialize Tavily search tool
tavily_search = TavilySearch(tavily_api_key=tavily_api_key, max_results=5)

@tool
def search_tavily(query: str) -> str:
    """Search the internet for information using Tavily search."""
    try:
        results = tavily_search.invoke({"query": query})
        return str(results)
    except Exception as e:
        return f"Error searching: {str(e)}"
