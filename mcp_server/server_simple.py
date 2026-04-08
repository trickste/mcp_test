from mcp.server.fastmcp import FastMCP
import random

# Initialize MCP server
mcp = FastMCP("math-server")

# ----------------------
# Math Tools
# ----------------------

@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers"""
    return a + b


@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a"""
    return a - b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers"""
    return a * b


@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide a by b"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# ----------------------
# Dice Tool
# ----------------------

@mcp.tool()
def roll_dice(faces: int = 6) -> int:
    """
    Roll a dice with given number of faces.
    Default is 6.
    """
    if faces <= 0:
        raise ValueError("Faces must be greater than 0")
    return random.randint(1, faces)


# ----------------------
# Run server
# ----------------------

if __name__ == "__main__":
    mcp.run()