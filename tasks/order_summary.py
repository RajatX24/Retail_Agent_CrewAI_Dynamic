from crewai import Task


def create_order_summary_task(agent):
    return Task(
        description=(
            "Using NL2SQL, fetch all orders for the given user ID from ORDERS, then summarise into a concise, human-readable order summary."
        ),
        expected_output=(
            "Brief summary: total orders, latest order (date and status), status breakdown, total spent."
        ),
        agent=agent,
    )
