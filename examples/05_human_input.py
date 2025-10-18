"""
Ejemplo 5: Interacción con Humanos
El agente puede solicitar input adicional del usuario cuando lo necesite
"""

import asyncio
from mcp_agent import FastAgent

fast = FastAgent("Agente con Input Humano")

@fast.agent(
    instruction="""Eres un asistente que ayuda a completar tareas. 
    Cuando necesites información adicional que no puedes inferir o calcular,
    solicita human input para obtener los datos necesarios.
    
    Ejemplos de cuándo solicitar input:
    - Preferencias personales del usuario
    - Información específica que solo el usuario conoce
    - Secuencias numéricas donde faltan datos
    - Detalles sobre pedidos o reservas""",
    human_input=True
)
async def main():
    async with fast.run() as agent:
        print("\n🤝 Demostrando Human Input - El agente puede pedirte información\n")
        
        # Estas consultas típicamente harán que el LLM solicite input humano
        await agent("¿Cuál es el siguiente número en la secuencia: 2, 4, 6, 8, ?")
        await agent("Toma mi pedido de pizza")
        await agent("¿Cuál es mi color favorito?")
        
        print("\n\n💬 Modo interactivo (escribe 'exit' para salir):\n")
        await agent.interactive()

if __name__ == "__main__":
    asyncio.run(main())
