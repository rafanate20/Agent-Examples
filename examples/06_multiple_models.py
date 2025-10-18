"""
Ejemplo 6: Múltiples Modelos
Diferentes agentes usando diferentes modelos de Ollama
"""

import asyncio
from mcp_agent import FastAgent

fast = FastAgent("Comparación de Modelos")

@fast.agent(
    "qwen_agente",
    instruction="Eres un asistente útil que responde en español de manera clara y concisa.",
    model="generic.qwen3:4b"
)
@fast.agent(
    "llama_agente",
    instruction="Eres un asistente útil que responde en español de manera clara y concisa.",
    model="generic.llama3.2:latest"
)
async def main():
    pregunta = "Explica en 2 oraciones qué es la inteligencia artificial"
    
    async with fast.run() as agent:
        print(f"\n🤖 Pregunta: {pregunta}\n")
        
        print("="*60)
        print("📊 Respuesta con Qwen 3:")
        print("="*60)
        respuesta_qwen = await agent.qwen_agente.send(pregunta)
        print(f"\n{respuesta_qwen}\n")
        
        print("="*60)
        print("📊 Respuesta con Llama 3.2:")
        print("="*60)
        respuesta_llama = await agent.llama_agente.send(pregunta)
        print(f"\n{respuesta_llama}\n")

if __name__ == "__main__":
    asyncio.run(main())
