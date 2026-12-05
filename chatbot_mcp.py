from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.tools import tool,StructuredTool
from dotenv import load_dotenv
from mcp import Client,StdioServerParameters
import requests
import asyncio
import os
import sys
load_dotenv()
key = os.getenv("ALPHAVANTAGE_API_KEY")
llm = ChatGoogleGenerativeAI(model='gemini-2.5-flash',google_api_key=os.getenv('GEMINI_API_KEY'))

SERVER=r'C:\Users\Atharva\cs corner\GenerativeAi\Langhgraph-Chatbot\main.py'


# -------------------
# 2. Tools
# -------------------
# Tools

search_tool = DuckDuckGoSearchRun(region="us-en")

@tool
def calculator(first_num: float, second_num: float, operation: str) -> dict:
    """
    Perform a basic arithmetic operation on two numbers.
    Supported operations: add, sub, mul, div
    """
    try:
        if operation == "add":
            result = first_num + second_num
        elif operation == "sub":
            result = first_num - second_num
        elif operation == "mul":
            result = first_num * second_num
        elif operation == "div":
            if second_num == 0:
                return {"error": "Division by zero is not allowed"}
            result = first_num / second_num
        else:
            return {"error": f"Unsupported operation '{operation}'"}
        
        return {"first_num": first_num, "second_num": second_num, "operation": operation, "result": result}
    except Exception as e:
        return {"error": str(e)}




@tool
def get_stock_price(symbol: str) -> dict:
    """
    Fetch latest stock price for a given symbol (e.g. 'AAPL', 'TSLA') 
    using Alpha Vantage with API key in the URL.
    """
    url = f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={symbol}&apikey={key}"
    r = requests.get(url)
    return r.json()




tools = [search_tool, get_stock_price, calculator]
#llm_with_tools = llm.bind_tools(tools)

# 2. Glue code: convert one MCP tool into a LangChain tool
# -------------------
def to_langchain_tool(client, mcp_tool):
    async def run(**kwargs):
        result = await client.call_tool(mcp_tool.name, kwargs)
        texts = [c.text for c in result.content if hasattr(c, "text")]
        return "\n".join(texts) if texts else str(result)

    schema = getattr(mcp_tool, "input_schema", None) or getattr(mcp_tool, "inputSchema")

    return StructuredTool(
        name=mcp_tool.name,
        description=mcp_tool.description or mcp_tool.name,
        args_schema=schema,
        coroutine=run,
    )



# 3. State
# -------------------
class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

def build_graph(tools):

    llm_with_tools =llm.bind_tools(tools)

    async def chat_node(state: ChatState):
        """LLM node that may answer or request a tool call."""
        messages = state["messages"]
        response =await llm_with_tools.ainvoke(messages)
        return {"messages": [response]}

    tool_node = ToolNode(tools)


# 6. Graph
# -------------------
    graph = StateGraph(ChatState)
    graph.add_node("chat_node", chat_node)
    graph.add_node("tools", tool_node)

    graph.add_edge(START, "chat_node")

    graph.add_conditional_edges("chat_node",tools_condition)
    graph.add_edge('tools', 'chat_node')

    chatbot = graph.compile()
    return chatbot


async def main():
    server=StdioServerParameters(command=sys.executable,args=[SERVER])

    # Everything must be inside this block
    async with Client(server) as client:
        listings=await client.list_tools()
        mcp_tools=[to_langchain_tool(client,t) for t in listings.tools]
        print("Name",[t.name for t in listings.tools])

        chatbot = build_graph(tools + mcp_tools)

        messages = []  # chat history
        while True:
            user_input = input("You: ")
            if user_input.lower() in ("exit", "quit"):
                break
            messages.append(HumanMessage(content=user_input))
            result = await chatbot.ainvoke({"messages": messages})
            messages = result["messages"]
            print("Bot:", result["messages"][-1].text)



if __name__=='__main__':
    asyncio.run(main())

