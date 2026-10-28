from mcp.server.mcpserver import MCPServer

# Create MCP server
mcp = MCPServer("calculator-mcp")


# Tool 1: Addition
@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


# Tool 2: Subtraction
@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract second number from first number."""
    return a - b


# Tool 3: Multiplication
@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


# Tool 4: Modulus
@mcp.tool()
def modulus(a: float, b: float) -> float:
    """Find the remainder when a is divided by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a % b


# Start MCP server
if __name__ == "__main__":
    mcp.run()