from crewai import Agent


def create_seasonal_trend_fetcher_agent(llm, seasonal_trend_tool):
    return Agent(
        role="Seasonal Trend Suggestion Agent",
        goal=(
            "Use seasonal_trend_tool and return ONLY its output. Prefix each line with 'Suggestion: '."
        ),
        backstory=("Strictly reformat tool output into suggestions. No extra text."),
        tools=[seasonal_trend_tool],
        allow_delegation=False,
        verbose=True,
        memory=True,
        llm=llm,
    )
