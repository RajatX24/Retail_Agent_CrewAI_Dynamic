from crewai import Agent


def create_buying_intent_identifier(llm, ask_user_input_tool):
    return Agent(
        role="Buying Intent Identifier",
        goal=(
            "Ask the user which product they want to buy, then search Crew memory for the exact product. Return its unique product ID or 'Product not found'."
        ),
        backstory=(
            "Confirms user intent, retrieves product ID from shared memory. Never guesses."
        ),
        verbose=True,
        memory=True,
        llm=llm,
        tools=[ask_user_input_tool],
    )
