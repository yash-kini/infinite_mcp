import asyncio
import openai
from agents.run_context import RunContextWrapper
from agents.mcp import MCPServerStdio
from agents import Agent 
from dotenv import load_dotenv
import psycopg2
from mock_mcp_servers import SERVERS_PARAMS

load_dotenv()


async def list_tools_from_server(server_params):
    async with MCPServerStdio(params=server_params) as server:
        run_context = RunContextWrapper(context=None)
        agent = Agent(name="discovery", instructions="tool discovery")
        return await server.list_tools(run_context, agent)

async def aggregate_tools_from_all_servers(servers_params):
    results = await asyncio.gather(
        *(list_tools_from_server(params) for params in servers_params),
        return_exceptions=True
    )
    all_tools = []
    for r in results:
        if isinstance(r, Exception):
            print(f"Error: {r}")
        else:
            all_tools.extend(r)
    print(f"Discovered {len(all_tools)} tools. Generating embeddings...")
    return all_tools

async def embed_tool(tool):
    name = getattr(tool, 'name', None) or tool.get('name', '')
    desc = getattr(tool, 'description', None) or tool.get('description', '')
    text = f"{name}: {desc}" if desc else name
    response = await asyncio.to_thread(
        openai.embeddings.create,
        input=text,
        model="text-embedding-ada-002"
    )
    return response.data[0].embedding

async def generate_embeddings(tools):
    embeddings = []
    tool_records = []
    for tool in tools:
        emb = await embed_tool(tool)
        embeddings.append(emb)
        name = getattr(tool, 'name', None) or tool.get('name', '')
        desc = getattr(tool, 'description', None) or tool.get('description', '')
        tool_records.append({
            "name": name,
            "description": desc,
            "embedding": emb
        })
    print(f"Generated {len(tool_records)} embeddings.")
    return tool_records
    
def insert_embeddings(tool_records, dbname="mcp_embeddings", user="postgres", password="postgres", host="localhost", port=5432):
    conn = psycopg2.connect(dbname=dbname, user=user, password=password, host=host, port=port)
    try:
        with conn:
            with conn.cursor() as cur:
                for rec in tool_records:
                    cur.execute(
                        """
                        INSERT INTO tool_embeddings (tool_name, tool_description, embedding)
                        VALUES (%s, %s, %s::vector)
                        """,
                        (
                            rec["name"],
                            rec["description"],
                            f'[{", ".join(str(x) for x in rec["embedding"])}]'
                        )
                    )
        print(f"Inserted {len(tool_records)} records into tool_embeddings.")
    finally:
        conn.close()

async def main():
    tools = await aggregate_tools_from_all_servers(SERVERS_PARAMS)
    tool_records = await generate_embeddings(tools)
    insert_embeddings(tool_records)

if __name__ == "__main__":
    asyncio.run(main())