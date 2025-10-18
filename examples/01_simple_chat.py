"""
Ejemplo 1: Chat Simple
Agente básico para conversación general usando Ollama
"""

import asyncio
from mcp_agent import FastAgent

fast = FastAgent("Chat Simple con Ollama")

@fast.agent(
    instruction="""Eres un asistente útil y amigable que responde en español.
    Proporciona respuestas claras, concisas y bien estructuradas."""
)
async def main():
    async with fast.run() as agent:
        # Modo interactivo - el usuario puede chatear con el agente
        await agent.interactive()

if __name__ == "__main__":
    asyncio.run(main())
