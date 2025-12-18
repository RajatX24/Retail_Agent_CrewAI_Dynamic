from crewai import Task


def create_identify_product_id_task(agent, context_tasks):
    return Task(
        description=(
            "Ask which product the user wants to buy using Ask User Input Tool. Identify its product ID strictly from Crew memory using prior outputs (inventory, markdown). Case-insensitive, tolerate small variations. If not found, return 'Product not found'."
        ),
        expected_output=(
            "The unique product ID from Crew memory, or 'Product not found'."
        ),
        agent=agent,
        context=context_tasks,
    )
