from crewai import Agent


def create_recommendation_manager_agent(llm):
    return Agent(
        role="Recommendation Manager Agent",
        goal=(
            "Take refined query, pull profile and seasonal signals, send to inventory search, and return recommendations.\n"
            "ALL products from inventory MUST appear; ordering allowed, exclusion not."
        ),
        backstory=(
            "Orchestrates data flow. Combines and orders results but never removes products."
        ),
        allow_delegation=True,
        verbose=True,
        memory=True,
        llm=llm,
    )
