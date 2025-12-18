from crewai import Task


def create_insert_into_cart_task(agent, context_tasks, cart_schema):
    return Task(
        description=(
            "Using NL2SQL, insert the given product ID into the CART table defined by:\n\n"
            f"{cart_schema}\n\n"
            "Generate and execute a valid SQL INSERT, then confirm success or report errors."
        ),
        expected_output=(
            "Confirmation that the product ID was inserted into CART, or an error message."
        ),
        agent=agent,
        context=context_tasks,
    )
