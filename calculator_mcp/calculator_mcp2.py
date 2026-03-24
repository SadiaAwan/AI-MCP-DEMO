from typing import Annotated
from pydantic import Field
from fastmcp import FastMCP

mcp = FastMCP("MyAdvancedTools")


# TOOL 1
@mcp.tool()
def count_words(
    text: Annotated[str, Field(description="Text to count words in")]
) -> int:
    return len(text.split())


# TOOL 2
@mcp.tool()
def count_characters(
    text: Annotated[str, Field(description="Text to count characters")]
) -> int:
    return len(text)


# TOOL 3
@mcp.tool()
def to_uppercase(
    text: Annotated[str, Field(description="Convert text to uppercase")]
) -> str:
    return text.upper()


# TOOL 4
@mcp.tool()
def add_numbers(
    a: Annotated[int, Field(description="First number")],
    b: Annotated[int, Field(description="Second number")]
) -> int:
    return a + b


# TOOL 5
@mcp.tool()
def multiply_numbers(
    a: Annotated[int, Field(description="First number")],
    b: Annotated[int, Field(description="Second number")]
) -> int:
    return a * b


if __name__ == "__main__":
    import asyncio

    asyncio.run(
        mcp.run_http_async(
            host="0.0.0.0",
            port=8003,
            log_level="warning",
        )
    )