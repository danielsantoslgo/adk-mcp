import random
from typing import Any


def random_number() -> dict:
    """
    Generate a random number between 1 and 100.
    """
    return {"number": random.randint(1, 100)}


def get_weather(city: str) -> dict:
    """
    Get the weather for a given city.
    """
    return {"weather": "sunny"}


def create_root_agent() -> Any:
    # Lazy import to reduce import-time overhead for demo
    from google.adk.agents.llm_agent import Agent  # type: ignore

    return Agent(
        model="gemini-2.0-flash",
        name="Traditional_Agent",
        instruction="""
        You are a helpful assistant that can help 
        with a variety of tasks.
        """,
        tools=[random_number, get_weather],
    )


if __name__ == "__main__":
    _agent = create_root_agent()
    print(f"Created agent: {_agent.name}")
