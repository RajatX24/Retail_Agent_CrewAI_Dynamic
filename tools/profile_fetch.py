from crewai.tools import BaseTool


class ProfileFetchTool(BaseTool):
    name: str = "Profile Fetch Tool"
    description: str = (
        "Fetch the user's stored shopping preferences: preferred brands, sizes, fit, budget."
    )

    def _run(self, query: str = "", limit: int = 1) -> str:
        print("\n📂 Fetching user profile data ...")
        profile = {
            "preferred_brand": "Allen Solly",
            "budget_range": "1500–3000",
            "preferred_fit": "Regular",
            "usual_size": "M",
        }
        print("✅ User profile retrieved.\n")
        return str(profile)


def create_profile_fetch_tool() -> ProfileFetchTool:
    return ProfileFetchTool()
