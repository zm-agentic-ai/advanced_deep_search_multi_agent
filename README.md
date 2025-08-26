Deep Research Multi-Agent System

This project implements a multi-agent research system that can handle complex research queries by orchestrating multiple specialized agents. The system uses LLMs, search APIs, and structured workflows to simulate how professional researchers work—breaking down queries, searching multiple sources, analyzing information, managing citations, and summarizing results.

🚀 How to Set Up and Run
1. Clone Repository
git clone https://github.com/zm-agentic-ai/advanced_deep_search_multi_agent.git
cd deep-research-agent

2. Install Dependencies

It is recommended to use a virtual environment:

python -m venv venv
source venv/bin/activate   # On macOS/Linux
venv\Scripts\activate      # On Windows


Then install requirements:

pip install -r requirements.txt

3. Environment Variables

Create a .env file in the root directory and add the following keys:

OPENAI_API_KEY=your_openai_api_key
GEMINI_API_KEY=your_google_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key

4. Run the System
python main.py


You will be prompted to:

Enter your name and email

Choose options to view history, start a new research query, or exit

💡 Example Research Questions

Here are some sample queries you can try:

"What are the latest advancements in renewable energy storage?"

"How does AI impact the job market in developing countries?"


🧩 Agents and Their Roles

This system is built using a multi-agent architecture:

1. Requirements Engineer

First point of contact for user queries.

Clarifies and structures the research goal.

Hands off to the Planner Agent.

2. Planner Agent

Breaks down the query into smaller sub-questions.

Designs a step-by-step research plan.

Passes tasks to the Lead Researcher.

3. Lead Researcher

Orchestrates the workflow.

Delegates tasks to:

Search Agent → gathers information

Reflection Agent → analyzes and identifies gaps

Citations Agent → manages references

Integrates results and forwards them to the Summarizer.

4. Search Agent

Performs multi-source web searches.

Retrieves factual and diverse information.

Uses the Tavily API for searching.

5. Reflection Agent

Critically analyzes findings.

Identifies gaps, limitations, and biases.

Suggests next steps for deeper research.

6. Citations Agent

Tracks sources.

Generates citations in standard formats (APA, MLA, etc.).

Produces bibliographies when needed.

7. Summarizer Agent

Produces the final user-facing summary.

Delivers concise executive summaries.

Provides clear insights with optional references.
