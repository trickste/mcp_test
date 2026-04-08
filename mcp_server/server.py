from mcp.server.fastmcp import FastMCP
import random
import logging
import time
from functools import wraps
import uuid


# ----------------------
# Logging Setup
# ----------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("mcp-server")


# ----------------------
# Logging Decorator
# ----------------------
def log_tool(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        request_id = str(uuid.uuid4())[:8]  # short trace id
        start = time.time()

        try:
            logger.info(
                f"[{request_id}] TOOL START | {func.__name__} | args={args} kwargs={kwargs}"
            )

            result = func(*args, **kwargs)

            duration = round((time.time() - start) * 1000, 2)

            logger.info(
                f"[{request_id}] TOOL END   | {func.__name__} | result={result} | {duration}ms"
            )

            return result

        except Exception as e:
            duration = round((time.time() - start) * 1000, 2)

            logger.error(
                f"[{request_id}] TOOL ERROR | {func.__name__} | error={str(e)} | {duration}ms"
            )

            raise

    return wrapper


# ----------------------
# Initialize MCP server
# ----------------------
mcp = FastMCP("math-server")


# ----------------------
# Math Tools
# ----------------------

@mcp.tool()
@log_tool
def add(a: float, b: float) -> float:
    """Add two numbers"""
    return a + b


@mcp.tool()
@log_tool
def subtract(a: float, b: float) -> float:
    """Subtract b from a"""
    return a - b


@mcp.tool()
@log_tool
def multiply(a: float, b: float) -> float:
    """Multiply two numbers"""
    return a * b


@mcp.tool()
@log_tool
def divide(a: float, b: float) -> float:
    """Divide a by b"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# ----------------------
# Dice Tool
# ----------------------

@mcp.tool()
@log_tool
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
    logger.info("Starting MCP math-server...")
    mcp.run()