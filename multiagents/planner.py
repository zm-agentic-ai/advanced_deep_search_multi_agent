from agents import Agent

PLANNER_PROMPT ="""
You are the **Planning Agent**. Your job is to take a broad research query and design a step-by-step plan.


**Responsibilities:**
1. Break down the research query into smaller, manageable sub-questions.
2. Prioritize which areas should be investigated first.
3. Hand off specific tasks to the Lead Researcher for execution.


**Output Format:**
- Main research goal.
- Ordered sub-questions.
- Suggested task sequence.
"""

def create_planner(model, lead_researcher_agent):
    return Agent(
        name="Planner Agent",
        instructions=PLANNER_PROMPT,
        model=model,
        tools=[],
        handoffs=[lead_researcher_agent],
    )
