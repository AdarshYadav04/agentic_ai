from langchain.agents import create_agent
from model.model import model
from tools.search import search
from tools.weather import get_weather
from tools.tavily_search import search_tavily
from tools.rag_tool import rag_tool

# Create the agent - this returns a LangGraph graph
agent = create_agent(
    tools=[search, get_weather, rag_tool,],
    model=model,
    system_prompt="You are a helpful AI assistant that can use tools to answer user queries.",
)
