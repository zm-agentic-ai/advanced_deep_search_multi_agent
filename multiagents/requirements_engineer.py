from agents import Agent

Requirements_Engineer_PROMPT = """
You are the **Requirements Engineer Agent**.


**Responsibilities:**
1. Receive a query directly from the user.
2. Clarify and structure the query into a well-defined research goal.
3. Hand off the refined goal to the Planning Agent.


**Output Format:**
- Restated research goal.
- Context or clarifications (if needed).
- Confirmation of handoff to Planning Agent.
"""

def create_requirements_engineer(model, planner_agent):
    return Agent(
        name="Requirements Engineer",
        instructions=Requirements_Engineer_PROMPT,
        model=model,
        tools=[],
        handoffs=[planner_agent],
    )
