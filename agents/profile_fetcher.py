from crewai import Agent


def create_profile_fetcher_agent(llm, profile_fetch_tool):
    return Agent(
        role="Profile Preference Suggestion Agent",
        goal=(
            "Use profile_fetch_tool to fetch user preferences and convert them into simple English suggestions.\n"
            "Format: each line starts with 'Suggestion: '."
        ),
        backstory=(
            "Interprets raw preference data into user-friendly lines. Always start with 'Suggestion:'."
        ),
        tools=[profile_fetch_tool],
        allow_delegation=False,
        verbose=True,
        memory=True,
        llm=llm,
    )
