import os
from agents import Agent, function_tool, RunContextWrapper
from tavily import TavilyClient
from utils.context import UserContext

# Tavily Client
tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

# Tool for Tavily Search
@function_tool
def searchTavily(query: str) -> str:
    print(f"Searching for {query}...")
    response = tavily_client.search(query)
    return response

# Prompt function that personalizes based on UserContext
def search_prompt(special_context: RunContextWrapper[UserContext], agent: Agent[UserContext]) -> str:
    return (
        f"You are the **Search Agent**. Your primary role is to perform deep, multi-source web searches "
        f"to gather accurate, diverse, and relevant information for ongoing research.\n\n"
        f"**Instructions:**\n"
        f"1. Carefully read the user's research query.\n"
        f"2. Search across multiple reliable sources (academic, news, technical, policy documents).\n"
        f"3. Return clear, well-structured findings that summarize key points.\n"
        f"4. Provide metadata when possible (source type, author, publication date).\n"
        f"5. Avoid personal opinions; only report factual findings.\n\n"
        f"User Name: {special_context.context.username}\n"
        f"Agent Name: {agent.name}\n"
        f"Research Query: {{query}}"
    )

# Factory to create Search Agent
def create_search_agent(model):
    return Agent[UserContext](
        name="Search Agent",
        instructions=search_prompt,
        model=model,
        tools=[searchTavily],
    )
