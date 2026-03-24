from fastmcp import FastMCP
from typing import Annotated
from pydantic import Field

mcp = FastMCP("Text Analysis Server")


@mcp.tool()
def count_words(
    text: Annotated[str, Field(description="Text to count words in")]
) -> int:
    """Counts how many words exist in a text."""
    return len(text.split())


@mcp.tool()
def reverse_text(
    text: Annotated[str, Field(description="Text to reverse")]
) -> str:
    """Reverses the given text."""
    return text[::-1]


if __name__ == "__main__":
    import asyncio

    asyncio.run(
        mcp.run_http_async(
            host="0.0.0.0",
            port=8002,
            log_level="warning",
        )
    )