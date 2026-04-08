from fastapi import FastAPI
from pydantic import BaseModel

from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient


# -----------------------------
# FastAPI App
# -----------------------------
app = FastAPI(title="MCP Agent API")


# -----------------------------
# Request Schema
# -----------------------------
class ChatRequest(BaseModel):
    query: str


# -----------------------------
# Global objects (initialized once)
# -----------------------------
client = None
tools = None
agent = None


# -----------------------------
# Startup: initialize MCP + Agent
# -----------------------------
@app.on_event("startup")
async def startup_event():
    global client, tools, agent

    # MCP client
    client = MultiServerMCPClient(
        {
            "math": {
                "transport": "http",
                "url": "http://127.0.0.1:9090/mcp",
            }
        }
    )

    # Load MCP tools
    tools = await client.get_tools()

    # LLM
    llm = ChatOllama(
        model="qwen2.5:7b-instruct",
        temperature=0
    )

    # Agent
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt="""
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


# -----------------------------
# Chat Endpoint
# -----------------------------
@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        result = await agent.ainvoke({
            "messages": [
                {"role": "user", "content": request.query}
            ]
        })

        # Extract final response
        final_message = result["messages"][-1].content

        return {
            "response": final_message
        }

    except Exception as e:
        return {
            "error": str(e)
        }


# -----------------------------
# Health Check
# -----------------------------
@app.get("/health")
def health():
    return {"status": "ok"}