import asyncio
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient



async def main():

    # MCP client (HTTP server)
    client = MultiServerMCPClient(
        {
            "math": {
                "transport": "http",
                "url": "http://127.0.0.1:9090/mcp",
            }
        }
    )

    # Automatically converts MCP tools → LangChain tools
    tools = await client.get_tools()

    # LLM
    llm = ChatOllama(
        model="qwen2.5:7b-instruct",
        temperature=0
    )

    # Agent (modern LangChain v1)
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt = """
You are a helpful assistant that can use tools.

IMPORTANT:
- When using tools, always use actual numeric outputs from previous tools.
- Do NOT pass placeholder strings like "result_of_x".
- If a tool returns a number, use that number in the next tool call.

Example:
1. roll_dice → returns 17
2. add(a=17, b=5)

Always follow this strictly.
"""
    )

    # Run
    result = await agent.ainvoke({
        "messages": [
            {"role": "user", "content": "Roll a 20 sided dice and then add 5 to it"}
        ]
    })

    print(result)


if __name__ == "__main__":
    asyncio.run(main())