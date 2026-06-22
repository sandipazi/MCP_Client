from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Calculator Server")


# TOOL
@mcp.tool()
def add(a: int, b: int) -> int:
    return a + b


# RESOURCE
@mcp.resource("calculator://rules")
def calculator_rules() -> str:
    return """
Calculator Rules:
- Supports addition only
- Inputs must be integers
"""


# PROMPT
@mcp.prompt()
def solve_step_by_step(problem: str) -> str:
    return f"Solve this problem step by step: {problem}"


if __name__ == "__main__":
    mcp.run()