'''from langchain_mcp_adapters import multiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq

from .env import load_dotenv
load_dotenv()

import asyncio

def async_main():
    client=multiServerMCPClient(
        {
            "math":{
                "command":"python",
                "args":["math_server.py"] , # ensure correcr path
                "transport":"stdio",
            },
            "weather":{
                "url":"http://127.0.0.1:8000/mcp",
                "transport":"streamable_http",}


        }
    )

    import os
    os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")

    tools=await client.get_tools()
    model =ChatGroq(model="qwen-qwq-32b")
    agent=create_react_agent(
        model,tools
    )
    math_response=await agent.ainvoke(
        {"messages":[{"role":"user","content":" what's (3+2) * 12?"}]}
    )
    print("math_response:",math_response['messages'][-1].content)

asyncio.run(main())   '''


from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import asyncio

load_dotenv()

async def async_main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "C:\\Users\\DELL\\anaconda3\\python.exe",
                "args": ["math_server.py"],
                "transport": "stdio",
            },

            "weather": {
                "command": "C:\\Users\\DELL\\anaconda3\\python.exe",
                "args":["weather.py"],
                "transport": "stdio",
                
            }
        }
    )

    tools = await client.get_tools()

    # ✅ STEP 2: DEBUG PRINT (PUT HERE)
    print("Loaded tools:")
    for t in tools:
        print(t.name)


    model = ChatGroq(model="llama-3.1-8b-instant")

    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt="You are a helpful assistant. Only use the provided tools. Do not call any external tools."
    )

    math_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "what's (3+5) * 12?"}]}
    )

    print("math_response:", math_response['messages'][-1].content)

    weather_response =await agent.ainvoke(
        {"messages": [{"role": "user", "content": "Use the get_weather tool to tell weather in Los Angeles"}]}
    )

    print("weather_response:", weather_response['messages'][-1].content)


asyncio.run(async_main())

