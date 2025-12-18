from crewai.tools import BaseTool


class AskUserInputTool(BaseTool):
    name: str = "Ask User Input Tool"
    description: str = (
        "Ask the user for missing information. Prints a question and returns the response."
    )

    def _run(self, query: str) -> str:
        print(f"\n🤔 {query}")
        response = input("💬 Your answer: ")
        return response


def create_ask_user_input_tool() -> AskUserInputTool:
    return AskUserInputTool()
