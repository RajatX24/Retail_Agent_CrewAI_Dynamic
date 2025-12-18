from crewai.tools import BaseTool


class SeasonalTrendTool(BaseTool):
    name: str = "Seasonal Trend Tool"
    description: str = (
        "Fetch the current season's fashion trends and relevant categories."
    )

    def _run(self, query: str = "") -> str:
        print("\n🍁 Fetching seasonal trends ...")
        trends = {
            "season": "Winter",
            "recommended_categories": ["Blazer", "Coat", "Sweater"],
        }
        print("✅ Seasonal trends retrieved.\n")
        return str(trends)


def create_seasonal_trend_tool() -> SeasonalTrendTool:
    return SeasonalTrendTool()
