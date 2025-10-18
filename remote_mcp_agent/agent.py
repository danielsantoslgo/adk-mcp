import json
import os
from typing import Any

from remote_mcp_agent.prompt import NOTION_PROMPT

# ---- MCP Library ----
# https://github.com/modelcontextprotocol/servers
# https://smithery.ai/

# ---- Notion -----
# https://developers.notion.com/docs/mcp
# https://github.com/makenotion/notion-mcp-server
# https://github.com/makenotion/notion-mcp-server/blob/main/scripts/notion-openapi.json

def create_root_agent() -> Any:
    """Create the Notion MCP agent lazily and only read env when needed."""
    # Lazy import to avoid loading heavy deps on import
    from google.adk.agents.llm_agent import Agent  # type: ignore
    from google.adk.tools.mcp_tool.mcp_toolset import (  # type: ignore
        MCPToolset,
        StdioServerParameters,
    )

    notion_api_key = os.getenv("NOTION_API_KEY")
    if notion_api_key is None:
        raise ValueError("NOTION_API_KEY is not set")

    notion_mcp_headers = json.dumps(
        {"Authorization": f"Bearer {notion_api_key}", "Notion-Version": "2022-06-28"}
    )

    return Agent(
        model="gemini-2.0-flash",
        name="Notion_MCP_Agent",
        instruction=NOTION_PROMPT,
        tools=[
            MCPToolset(
                connection_params=StdioServerParameters(
                    command="npx",
                    args=["-y", "@notionhq/notion-mcp-server"],
                    env={"OPENAPI_MCP_HEADERS": notion_mcp_headers},
                )
            ),
        ],
    )


if __name__ == "__main__":
    _agent = create_root_agent()
    print(f"Created agent: {_agent.name}")
