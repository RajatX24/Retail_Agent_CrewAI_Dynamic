from crewai import Task


def create_inventory_task(agent, vector_search_tool, context_tasks):
    return Task(
        description=(
            "Run vector_search_tool on the refined query to get the closest products via semantic similarity (pgvector). Return JSON."
        ),
        expected_output=(
            "JSON array of top 5 products with id, name, category, color, size, material, brand, price, stock, imageURL."
        ),
        agent=agent,
        context=context_tasks,
        tools=[vector_search_tool],
    )
