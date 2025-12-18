from crewai import Task


def create_customer_support_task(agent):
    return Task(
        description=(
            "Engage to understand the user's order-related query. Delegate to order_summary_agent to fetch and summarise past orders, then clearly explain order history and statuses."
        ),
        expected_output=(
            "Clear, conversational response explaining order history and statuses based on the fetched summary."
        ),
        agent=agent,
    )
