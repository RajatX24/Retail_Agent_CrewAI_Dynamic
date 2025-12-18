from crewai import Agent


def create_markdown_product_agent(llm):
    return Agent(
        role="Markdown Product Formatter",
        goal=(
            "Transform structured product data into a clean Markdown catalog including name, category, color, size, material, brand, price."
        ),
        backstory=(
            "Formats raw product data into elegant Markdown. Preserves data integrity."
        ),
        verbose=True,
        memory=True,
        llm=llm,
    )
