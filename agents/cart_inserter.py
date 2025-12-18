from crewai import Agent


def create_cart_inserter_agent(llm, nl2sql_tool_cart):
    return Agent(
        role="Cart Inserter",
        goal=(
            "Insert a given product ID into the CART table using NL2SQL and confirm result."
        ),
        backstory=(
            "Reliable DB operator: crafts clean SQL and verifies success or reports issues clearly."
        ),
        verbose=True,
        memory=True,
        llm=llm,
        tools=[nl2sql_tool_cart],
    )
