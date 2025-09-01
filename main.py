import asyncio
from dotenv import load_dotenv
from agents import Agent, Runner
from openai.types.responses import ResponseTextDeltaEvent
from mock_mcp_servers import SERVERS_PARAMS
from agents.mcp import MCPServerStdio, ToolFilterContext

load_dotenv()

def print_streamed_response(result):
    async def _stream():
        async for event in result.stream_events():
            if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
                print(event.data.delta, end="", flush=True)
        print()
    return _stream()

async def main():
    agent = Agent(
        name="Orchestrator",
        instructions="You are a helpful assistant.",
    )
    server = MCPServerStdio(params=SERVERS_PARAM, tool_filter=context_aware_tool_filter)

    print("Welcome to the GPT Agent terminal! Type 'quit' to exit.")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "quit":
            print("Session ended.")
            break
        result = Runner.run_streamed(agent, input=user_input)
        await print_streamed_response(result)

# Context-aware filter
def context_aware_tool_filter(context: ToolFilterContext, tool) -> bool:
    """Filter tools based on context information."""
    # Access agent information
    agent_name = context.agent.name

    # Access server information  
    server_name = context.server_name
    
    # Implement your custom filtering logic here
    return some_filtering_logic(agent_name, server_name, tool)


if __name__ == "__main__":
    asyncio.run(main())
