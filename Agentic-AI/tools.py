
import logging
from decimal import Decimal, localcontext
from langchain_core.tools import tool, ToolException

logger = logging.getLogger(__name__)


def validate_number(value: Decimal) -> None:
    """Validate that the input is a finite number."""
    if not value.is_finite():
        raise ToolException("Input must be a finite number.")


@tool
def add(a: Decimal, b: Decimal) -> str:
    """Add two numbers and return the result."""
    validate_number(a)
    validate_number(b)

    with localcontext() as ctx:
        ctx.prec = 38
        result = a + b

    logger.info("Addition executed successfully")
    return str(result)


@tool
def subtract(a: Decimal, b: Decimal) -> str:
    """Subtract the second number from the first number."""
    validate_number(a)
    validate_number(b)

    with localcontext() as ctx:
        ctx.prec = 38
        result = a - b

    logger.info("Subtraction executed successfully")
    return str(result)


@tool
def multiply(a: Decimal, b: Decimal) -> str:
    """Multiply two numbers and return the result."""
    validate_number(a)
    validate_number(b)

    with localcontext() as ctx:
        ctx.prec = 38
        result = a * b

    logger.info("Multiplication executed successfully")
    return str(result)


@tool
def divide(a: Decimal, b: Decimal) -> str:
    """Divide the first number by the second number."""
    validate_number(a)
    validate_number(b)

    if b == 0:
        raise ToolException("Cannot divide by zero.")

    with localcontext() as ctx:
        ctx.prec = 38
        result = a / b

    logger.info("Division executed successfully")
    return str(result)


calculator_tools = [add, subtract, multiply, divide]

for calculator_tool in calculator_tools:
    calculator_tool.handle_tool_error = True
    calculator_tool.handle_validation_error = True
