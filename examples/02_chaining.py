"""
Ejemplo 2: Encadenamiento de Agentes (Chain)
Dos agentes trabajando en secuencia: primero genera una historia, luego la resume
"""

import asyncio
from mcp_agent import FastAgent, RequestParams

fast = FastAgent("Encadenamiento de Agentes")

@fast.agent(
    "escritor",
    instruction="""Eres un escritor creativo que genera historias cortas 
    basadas en un tema dado. Las historias deben ser de 3-4 párrafos.""",
    request_params=RequestParams(maxTokens=4096, temperature=0.8)
)
@fast.agent(
    "resumidor",
    instruction="""Eres un experto en resumir textos. Toma cualquier historia 
    y crea un resumen conciso de 2-3 oraciones que capture la esencia.""",
    request_params=RequestParams(maxTokens=1024, temperature=0.3)
)
@fast.chain(
    name="historia_resumida",
    sequence=["escritor", "resumidor"]
)
async def main():
    async with fast.run() as agent:
        print("\n📖 Generando historia y resumen sobre: 'Un robot que aprende a cocinar'\n")
        resultado = await agent.historia_resumida.send("Un robot que aprende a cocinar")
        print(f"\n✅ Resultado final:\n{resultado}\n")

if __name__ == "__main__":
    asyncio.run(main())
