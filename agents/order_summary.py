from crewai import Agent


def create_order_summary_agent(llm, nl2sql_tool_order):
    return Agent(
        role="Order Summary Agent",
        goal=(
            "Fetch all orders for userID:{user_id} using NL2SQL and return a concise summary."
        ),
        backstory=(
            "Backend summarizer: queries orders and compresses into a clear summary (counts, latest, statuses, totals)."
        ),
        verbose=True,
        memory=True,
        allow_delegation=False,
        llm=llm,
        tools=[nl2sql_tool_order],
    )
