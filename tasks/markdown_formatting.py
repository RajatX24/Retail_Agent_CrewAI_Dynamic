from crewai import Task


def create_markdown_formatting_task(agent, context_tasks):
    return Task(
        description=(
            "Format a list of product entries into a Markdown catalog. Each entry should include name, category, color, size, material, brand, and price."
        ),
        expected_output=(
            "A single Markdown document listing all products in the specified format."
        ),
        agent=agent,
        context=context_tasks,
    )
