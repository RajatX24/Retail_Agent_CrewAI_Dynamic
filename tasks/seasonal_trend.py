from crewai import Task


def create_seasonal_trend_task(agent):
    return Task(
        description=(
            "Call seasonal_trend_tool and return the season name plus recommended categories."
        ),
        expected_output="Season name and category list, nothing else.",
        agent=agent,
    )
