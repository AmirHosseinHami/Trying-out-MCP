import asyncio
import os
from contextlib import AsyncExitStack

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from openai import OpenAI



llm = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL"),  # https://api.avalai.ir/v1
)


class MCPClient:
    def __init__(self):
        self.session = None
        self.exit_stack = AsyncExitStack()

    
    async def connect(self, server_path: str):
        server_params = StdioServerParameters(
            command="python",
            args=[server_path],
        )

        stdio_transport = await self.exit_stack.enter_async_context(
            stdio_client(server_params)
        )

        stdio, write = stdio_transport

        self.session = await self.exit_stack.enter_async_context(
            ClientSession(stdio, write)
        )

        await self.session.initialize()

        tools = (await self.session.list_tools()).tools
        print("Connected tools:", [t.name for t in tools])

  
    async def ask(self, query: str):

        
        tool_list = await self.session.list_tools()

        tools_schema = []
        for t in tool_list.tools:
            tools_schema.append(
                {
                    "type": "function",
                    "function": {
                        "name": t.name,
                        "description": t.description,
                        "parameters": t.inputSchema,
                    },
                }
            )

        
        resp = llm.chat.completions.create(
            model="gpt-5-nano",
            messages=[{"role": "user", "content": query}],
            tools=tools_schema,
        )

        msg = resp.choices[0].message

        
        if msg.tool_calls:

            call = msg.tool_calls[0]
            tool_name = call.function.name
            tool_args = eval(call.function.arguments)

            print(f"Calling tool: {tool_name}")

            result = await self.session.call_tool(tool_name, tool_args)

            
            final = llm.chat.completions.create(
                model="gpt-5-nano",
                messages=[
                    {"role": "user", "content": query},
                    msg,
                    {
                        "role": "tool",
                        "content": result.content,
                        "tool_call_id": call.id,
                    },
                ],
            )

            print(final.choices[0].message.content)

        else:
            print(msg.content)

    async def close(self):
        await self.exit_stack.aclose()



async def main():
    client = MCPClient()

    await client.connect(r"C:\Users\mrham\Desktop\emb_final\mcp_server\main.py")

    while True:
        q = input("Query: ")
        if q == "quit":
            break
        await client.ask(q)

    await client.close()


if __name__ == "__main__":
    asyncio.run(main())
