import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions, AssistantMessage, ResultMessage

with open("instructions.txt") as f:
    INSTRUCTIONS = f.read()

async def main():
    options = ClaudeAgentOptions(
        system_prompt=INSTRUCTIONS,
        allowed_tools=["Read", "Bash"],
        max_turns=10,
    )
    async for message in query(prompt="Run the review.", options=options):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if hasattr(block, "text"):
                    print(block.text)
                elif hasattr(block, "name"):
                    print(f"\n>> TOOL CALL: {block.name}\n")
        elif isinstance(message, ResultMessage):
            print("\n--- RUN SUMMARY ---")
            print("Status:", message.subtype)
            print("Turns:", message.num_turns)
            print("Cost (USD):", message.total_cost_usd)

asyncio.run(main())
