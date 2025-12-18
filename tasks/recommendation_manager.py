from crewai import Task


def create_recommendation_manager_task(agent):
    return Task(
        description=(
            "Take refined query, get profile and seasonal outputs, enrich the query, send it to inventory search, and present ranked recommendations."
        ),
        expected_output=(
            "Ranked product list with brief rationale tying profile, season, and search relevance."
        ),
        agent=agent,
    )
