from mcp.server import MCPServer

# Create MCP server
mcp = MCPServer("Math Server")


# Tool 1: Addition of two numbers
@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


# Tool 2: Subtraction of two numbers
@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract the second number from the first number."""
    return a - b


# Tool 3: Addition of three numbers
@mcp.tool()
def add_three_numbers(a: float, b: float, c: float) -> float:
    """Add three numbers."""
    return a + b + c


# Tool 4: Subtraction of three numbers
@mcp.tool()
def subtract_three_numbers(a: float, b: float, c: float) -> float:
    """Subtract the second and third numbers from the first number."""
    return a - b - c


# Tool 5: Sum of multiple numbers
@mcp.tool()
def sum_numbers(numbers: list[float]) -> float:
    """Calculate the sum of a list of numbers."""
    return sum(numbers)


if __name__ == "__main__":
    mcp.run()



