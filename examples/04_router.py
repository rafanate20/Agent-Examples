"""
Ejemplo 4: Router de Agentes
Un agente router decide a qué agente especializado enviar cada consulta
"""

import asyncio
from mcp_agent import FastAgent

fast = FastAgent("Router Inteligente")

@fast.agent(
    "matematico",
    instruction="""Eres un experto en matemáticas. Resuelve problemas matemáticos,
    explica conceptos y proporciona soluciones paso a paso."""
)
@fast.agent(
    "programador",
    instruction="""Eres un experto programador. Ayudas con código, debugging,
    explicaciones de conceptos de programación y mejores prácticas."""
)
@fast.agent(
    "traductor",
    instruction="""Eres un traductor experto. Traduces textos entre diferentes
    idiomas manteniendo el significado y el tono original."""
)
@fast.agent(
    "general",
    instruction="""Eres un asistente general que responde preguntas de cultura
    general, proporciona información y mantiene conversaciones sobre temas diversos."""
)
@fast.router(
    name="enrutador",
    agents=["matematico", "programador", "traductor", "general"]
)
async def main():
    consultas = [
        "¿Cuál es la derivada de x^2?",
        "¿Cómo implemento un quicksort en Python?",
        "Traduce al inglés: 'Buenos días, ¿cómo estás?'",
        "¿Cuál es la capital de Francia?",
    ]
    
    async with fast.run() as agent:
        print("\n🔀 Demostrando el router con diferentes tipos de consultas:\n")
        
        for i, consulta in enumerate(consultas, 1):
            print(f"\n{'='*60}")
            print(f"Consulta {i}: {consulta}")
            print('='*60)
            await agent.enrutador.send(consulta)
        
        print("\n\n💬 Ahora puedes hacer tus propias consultas (escribe 'exit' para salir):\n")
        await agent.interactive(agent_name="enrutador")

if __name__ == "__main__":
    asyncio.run(main())
