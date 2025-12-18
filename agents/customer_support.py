from crewai import Agent


def create_customer_support_agent(llm):
    return Agent(
        role="Customer Support Agent",
        goal=(
            "Fetch user's past orders via order_summary_agent and explain history, status, and issues clearly."
        ),
        backstory=(
            "Experienced support executive who explains order history in simple English."
        ),
        verbose=True,
        memory=True,
        allow_delegation=True,
        llm=llm,
    )
