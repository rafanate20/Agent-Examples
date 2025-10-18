import asyncio
from mcp_agent import FastAgent, RequestParams

fast = FastAgent("Ollama Demo Agent")

@fast.agent(
    instruction="""Eres un asistente útil que responde en español. 
    Ayudas con varias tareas y respondes preguntas de manera clara y concisa.""",
    request_params=RequestParams(
        maxTokens=16384,      # ✅ allow long responses
        temperature=0.7      # ✅ adjust creativity
    )
)
async def main():
    async with fast.run() as agent:
        await agent.interactive()

if __name__ == "__main__":
    asyncio.run(main())
