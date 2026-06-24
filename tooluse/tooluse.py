import anthropic
from anthropic.types import ToolParam
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()

# Define a tool Claude can use
tools: list[ToolParam] = [
    {
        "name": "get_weather",
        "description": "Get weather for a city.",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "City name"},
            },
            "required": ["city"],
            "additionalProperties": False,
        },
    }
]

# Ask about weather
response = client.messages.create(
    model="claude-haiku-4-5",
    max_tokens=1024,
    tools=tools,
    messages=[{"role": "user", "content": "What's the weather in Tokyo?"}],
)

# If Claude wants to use a tool, run it and ask again
if response.stop_reason == "tool_use":
    tool = [b for b in response.content if b.type == "tool_use"][0]
    city = tool.input["city"]

    # Show what Claude asked for
    print(f"Claude called get_weather(city='{city}')")

    # Give Claude the result
    response = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=1024,
        tools=tools,
        messages=[
            {"role": "user", "content": "What's the weather in Tokyo?"},
            {"role": "assistant", "content": response.content},
            {"role": "user", "content": [{"type": "tool_result", "tool_use_id": tool.id, "content": "Sunny, 28°C"}]},
        ],
    )

# Print Claude's answer
for block in response.content:
    if block.type == "text":
        print(block.text)
