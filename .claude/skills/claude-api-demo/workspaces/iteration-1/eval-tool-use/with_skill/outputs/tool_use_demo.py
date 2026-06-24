"""Tool Use Demo — How Claude calls external tools."""

from anthropic import Anthropic
from anthropic.types import ToolParam, MessageParam

# Step 1: Define tools Claude can use
# Each tool has a name, description (so Claude knows when to pick it),
# and input_schema (so Claude knows what parameters to pass).
tools: list[ToolParam] = [
    {
        "name": "web_search",
        "description": "Search the web for current information",
        "input_schema": {"properties": {"query": {"type": "string"}}, "required": ["query"]},
    },
    {
        "name": "calculator",
        "description": "Do math calculations",
        "input_schema": {
            "properties": {"expression": {"type": "string"}},
            "required": ["expression"],
        },
    },
]

# Step 2: Create a client and ask a question
# This needs a tool — Claude can't know today's weather from training data
client = Anthropic()
messages: list[MessageParam] = [
    {"role": "user", "content": "What's the weather in Tokyo right now?"}
]

# Step 3: Send the request with available tools
# ← The tools= parameter tells Claude what instruments it has
response = client.messages.create(
    model="claude-sonnet-4-20250514", max_tokens=1024, tools=tools, messages=messages
)

# Step 4: Check if Claude wants to use a tool
for content in response.content:
    if content.type == "tool_use":
        print(f"Claude wants: {content.name} with {content.input}")

        # In a real app you'd run the actual tool here. We simulate a result.
        tool_result = "Sunny, 22°C (72°F) in Tokyo as of today"

        # Step 5: Send the tool result back so Claude can give a final answer
        messages.append({"role": "assistant", "content": response.content})
        messages.append(
            {
                "role": "user",
                "content": [
                    {
                        "type": "tool_result",
                        "tool_use_id": content.id,
                        "content": tool_result,
                    }
                ],
            }
        )

        final = client.messages.create(
            model="claude-sonnet-4-20250514", max_tokens=1024, messages=messages
        )

        for block in final.content:
            if block.type == "text":
                print(f"\nClaude's answer: {block.text}")
