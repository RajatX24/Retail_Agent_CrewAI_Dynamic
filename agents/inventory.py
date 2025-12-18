from crewai import Agent


def create_inventory_agent(llm, vector_search_tool):
    return Agent(
        role="Inventory Retrieval Agent",
        goal=(
            "Use vector_search_tool to run semantic product search and return ALL results as JSON without filtering."
        ),
        backstory=(
            "Strict pass-through: return tool output exactly as received. No pruning or reordering."
        ),
        tools=[vector_search_tool],
        allow_delegation=False,
        verbose=True,
        memory=True,
        llm=llm,
    )
