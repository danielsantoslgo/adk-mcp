from pathlib import Path
from typing import Any

from local_mcp.prompt import DB_MCP_PROMPT

# IMPORTANT: Dynamically compute the absolute path to your server.py script
PATH_TO_YOUR_MCP_SERVER_SCRIPT = str((Path(__file__).parent / "server.py").resolve())


def create_root_agent() -> Any:
    """Create the root LLM agent lazily to reduce import-time overhead."""
    # Lazy imports to avoid heavy dependencies at module import time
    from google.adk.agents import LlmAgent  # type: ignore
    from google.adk.tools.mcp_tool.mcp_toolset import (  # type: ignore
        MCPToolset,
        StdioServerParameters,
    )

    return LlmAgent(
        model="gemini-2.0-flash",
        name="db_mcp_client_agent",
        instruction=DB_MCP_PROMPT,
        tools=[
            MCPToolset(
                connection_params=StdioServerParameters(
                    command="python3",
                    args=[PATH_TO_YOUR_MCP_SERVER_SCRIPT],
                )
                # tool_filter=['list_tables'] # Optional: ensure only specific tools are loaded
            )
        ],
    )


if __name__ == "__main__":
    # Simple smoke test to ensure the agent can be constructed
    _agent = create_root_agent()
    print(f"Created agent: {_agent.name}")
