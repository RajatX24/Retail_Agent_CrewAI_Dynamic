from crewai import Task


def create_profile_fetch_task(agent):
    return Task(
        description=(
            "Use profile_fetch tool to retrieve stored shopping preferences and hand them to the recommendation flow."
        ),
        expected_output="Concise preference summary (brands, budget, size, fit).",
        agent=agent,
    )
