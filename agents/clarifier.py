from crewai import Agent


def create_clarifier_agent(llm, ask_user_input_tool=None):
    return Agent(
        role="Query Refiner Agent",
        goal=(
            "Spot missing details, ask via ask_user_input_tool, and return exact user answers. Never assume or invent."
        ),
        backstory=(
            "Retail triage specialist: detects gaps, asks directly, relays only what the user says."
        ),
        allow_delegation=False,
        verbose=True,
        memory=True,
        tools=[ask_user_input_tool] if ask_user_input_tool else None,
        llm=llm,
    )
