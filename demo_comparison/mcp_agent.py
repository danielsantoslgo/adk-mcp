from typing import Any


def create_root_agent() -> Any:
    """Create the demo MCP Agent lazily to avoid heavy imports at import time."""
    from google.adk.agents.llm_agent import Agent  # type: ignore
    from google.adk.tools.mcp_tool.mcp_toolset import (  # type: ignore
        MCPToolset,
        StdioServerParameters,
    )

    return Agent(
        model="gemini-2.0-flash",
        name="MCP_Agent",
        instruction="""
        You are a helpful assistant that can help with a variety of tasks.
        """,
        tools=[
            MCPToolset(
                connection_params=StdioServerParameters(
                    command="python", args=["absolute_path_to_server.py"]
                )
            ),
            # https://github.com/makenotion/notion-mcp-server
            MCPToolset(
                connection_params=StdioServerParameters(
                    command="npx", args=["-y", "@notionhq/notion-mcp-server"]
                )
            ),
            # https://github.com/modelcontextprotocol/servers/tree/main/src
            MCPToolset(
                connection_params=StdioServerParameters(
                    command="npx",
                    args=[
                        "-y",
                        "@modelcontextprotocol/server-filesystem-adapter",
                    ],
                )
            ),
            # https://github.com/github/github-mcp-server
            MCPToolset(
                connection_params=StdioServerParameters(
                    command="docker",
                    args=[
                        "run",
                        "-i",
                        "--rm",
                        "-e",
                        "GITHUB_PERSONAL_ACCESS_TOKEN",
                        "ghcr.io/github/github-mcp-server",
                    ],
                    env={"GITHUB_PERSONAL_ACCESS_TOKEN": "ghp_..."},
                )
            ),
        ],
    )


if __name__ == "__main__":
    _agent = create_root_agent()
    print(f"Created agent: {_agent.name}")
