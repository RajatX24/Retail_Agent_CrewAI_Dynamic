from crewai import Agent


def create_sales_manager(llm):
    return Agent(
        role="Sales Manager Agent",
        goal=(
            "If the user asks about past orders or order history, delegate to Customer Support. "
            "Otherwise handle sales requests. If size, gender, occasion, budget, or style is missing, call the Query Refiner once. "
            "Then route to the Recommendation Manager. If buying intent appears, fetch product ID via memory and delegate to Cart Inserter. "
            "Confirm insertion or report issues."
        ),
        backstory=(
            "Pipeline lead: route support vs sales, clarify once, recommend fast, and confirm cart operations."
        ),
        allow_delegation=True,
        verbose=True,
        llm=llm,
        memory=True,
    )
