import asyncio
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

from mcp_use import MCPAgent, MCPClient
import os

async def run_memory_chat():
    """Run a chat using MCPAgent's built-in conversation memory."""
    # Load environment variables for API keys
    load_dotenv()
    os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

    # Config file path - change this to your config file
    config_file = "server/weather.json"

    print("Initializing chat...")

    # Create MCP client and agent with memory enabled
    client = MCPClient.from_config_file(config_file)
    llm = ChatOpenAI(model="gpt-4o-mini")

    # Create agent with memory_enabled = True
    agent = MCPAgent(
        llm=llm,
        client=client,
        max_steps=15,
        memory_enabled=True # Enable built-in conversation memory
    )

    print("\n===== Interactive MCP Chat =====")
    print("Type 'exit' or 'quit' to end the chat.")
    print("Type 'clear' to clear the memory.")
    print("================================\n")

    try:
        # Main chat loop
        while True:
            # Get user input
            user_input = input("You: ")
            
            # Check for exit commands
            if user_input.lower() in ["exit", "quit"]:
                print("\nGoodbye!")
                break
                
            # Check for clear command
            elif user_input.lower() == "clear":
                agent.memory.clear()
                print("\nConversation history cleared.")
                continue

            # Get response from agent
            print("\nAssistant: ", end="", flush=True)

            try:
                # Run the agent with user input (memory handling is automatic)
                response = await agent.run(user_input)
                print(response)
            except Exception as e:
                print(f"\nError: {e}")
            
    finally:
        # Clean up
        if client and client.sessions:
            await client.close_all_sessions()


if __name__ == "__main__":
    asyncio.run(run_memory_chat())