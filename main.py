import asyncio
import os
from dotenv import load_dotenv, find_dotenv

# Load environment
_ = load_dotenv(find_dotenv())
OPEN_AI_KEY = os.getenv("OPENAI_API_KEY")
if not OPEN_AI_KEY:
    raise RuntimeError("OPENAI_API_KEY is required in environment")
os.environ["OPENAI_API_KEY"] = OPEN_AI_KEY

gemini_api_key = os.getenv("GEMINI_API_KEY")

from multiagents.summarizer import create_summarizer_agent
from multiagents.search import create_search_agent
from multiagents.reflection import create_reflection_agent
from multiagents.citations import create_citations_agent
from multiagents.lead_researcher import create_lead_researcher
from multiagents.planner import create_planner
from multiagents.requirements_engineer import create_requirements_engineer
from utils.history import load_or_create_user_file, save_prompt_to_history, view_history
from agents import Runner, AsyncOpenAI, OpenAIChatCompletionsModel
from openai.types.responses import ResponseTextDeltaEvent
from utils.context import UserContext



# LLM
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
llm_model = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash-lite",
    openai_client=external_client
)

# Instantiate agents
summarizer_agent = create_summarizer_agent(llm_model)
search_agent = create_search_agent(llm_model)
reflection_agent = create_reflection_agent(llm_model)
citations_agent = create_citations_agent(llm_model)
lead_researcher_agent = create_lead_researcher(
    llm_model, search_agent.as_tool("search_agent", "Search web"), 
    reflection_agent.as_tool("reflection_agent", "Analyze info"),
    citations_agent.as_tool("citations_agent", "Generate citations"),
    summarizer_agent
)
planner_agent = create_planner(llm_model, lead_researcher_agent)
requirements_engineer = create_requirements_engineer(llm_model, planner_agent)

async def call_agent():
    username = input("Enter your name: ").strip()
    email = input("Enter your email: ").strip()
    history_file = load_or_create_user_file(email, username)

    user_context = UserContext(username=username, email=email, history_file=history_file)

    while True:
        print("\nChoose an option:\n1. View History\n2. New Query\n3. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            view_history(history_file)
        elif choice == "2":
            query = input("Enter research query: ").strip()
            save_prompt_to_history(history_file, query)

            output = Runner.run_streamed(
                starting_agent=requirements_engineer,
                input=query,
                context=user_context
            )

            async for event in output.stream_events():
                from openai.types.responses import ResponseTextDeltaEvent
                if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
                    print(event.data.delta, end="", flush=True)
            print()
        elif choice == "3":
            break


if __name__ == "__main__":
    asyncio.run(call_agent())
