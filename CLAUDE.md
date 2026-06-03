# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Setup
uv venv && source .venv/bin/activate
uv pip install -e .

# Run MCP server
uv run main.py

# Run all tests
uv run pytest

# Run a single test
uv run pytest tests/test_document.py::TestBinaryDocumentToMarkdown::test_binary_document_to_markdown_with_docx
```

## Architecture

This project is an MCP (Model Context Protocol) server built with `FastMCP`. The server exposes Python functions as tools that AI assistants can call.

**Entry point:** `main.py` — creates the `FastMCP` instance, imports tool functions, and registers each one with `mcp.tool()(function)`.

**Tools:** Plain Python functions in `tools/`. They are not MCP-aware; registration happens exclusively in `main.py`. `tools/document.py` contains a utility function (`binary_document_to_markdown`) used to convert binary document data (PDF, DOCX) to markdown via `markitdown`. `tools/math.py` has the `add` tool as a reference example.

**Tests:** `tests/` uses pytest. Binary fixture files (PDF, DOCX) live in `tests/fixtures/`.

## Defining MCP Tools

Tools are plain Python functions. Register them in `main.py`:

```python
from tools.my_module import my_function
mcp.tool()(my_function)
```

Use `pydantic.Field` for parameter descriptions (required for MCP to expose parameter metadata):

```python
from pydantic import Field

def my_tool(
    param1: str = Field(description="What this parameter does"),
    param2: int = Field(description="What this parameter does"),
) -> str:
    """One-line summary.

    Detailed explanation of what the tool does.

    When to use:
    - Situation A
    - Situation B

    When NOT to use:
    - Situation C

    Examples:
    >>> my_tool("foo", 42)
    "result"
    """
```

The docstring is the tool's description exposed to the AI — write it for an AI consumer, not a human developer. Cover when to use (and not use) the tool and include concrete input/output examples.
