from crewai import Task


def create_clarify_task(agent):
    return Task(
        description=(
            "Find missing details in the user's request using the product schema, ask 1-3 questions with ask_user_input_tool, and capture exact answers.\n"
            "User input: {user_input}\nProduct schema: {product_schema}"
        ),
        expected_output=(
            "Short summary of user's verbatim answers to each clarifying question."
        ),
        agent=agent,
        human_input=True,
    )
