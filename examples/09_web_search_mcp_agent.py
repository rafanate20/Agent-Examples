"""
Ejemplo 9: Agente de Búsqueda Web con MCP Fetch Server
Usa el modelo II-Search-4B (optimizado para búsqueda) con el servidor
MCP fetch para buscar información en internet cuando el usuario lo solicita.

El agente detecta automáticamente cuando necesita buscar información online
y usa el tool 'fetch' del servidor MCP para obtener contenido de URLs.
"""

import asyncio
from mcp_agent import FastAgent, RequestParams

fast = FastAgent("Agente de Búsqueda Web", parse_cli_args=False)

@fast.agent(
    name="web_search_agent",
    instruction="""Eres un asistente inteligente especializado en búsqueda de información.

    IMPORTANTE: Tienes acceso a internet mediante el tool 'fetch' del servidor MCP.
    
    Cuando el usuario solicite información que requiera búsqueda en internet:
    1. Identifica las URLs relevantes para buscar (Wikipedia, sitios oficiales, etc.)
    2. Usa el tool 'fetch' para obtener el contenido de esas URLs
    3. Analiza la información obtenida
    4. Responde de forma clara y estructurada en español
    
    Ejemplos de solicitudes que requieren búsqueda web:
    - "¿Qué es...?" sobre temas actuales o específicos
    - "Busca información sobre..."
    - "¿Cuál es el estado actual de...?"
    - "Dame detalles sobre..."
    
    Para búsquedas efectivas:
    - Usa URLs de fuentes confiables (Wikipedia, sitios oficiales, docs, etc.)
    - Si necesitas más información, puedes hacer múltiples fetches
    - Resume la información de forma clara y concisa
    
    Si la pregunta NO requiere búsqueda web (conversación general, cálculos, etc.),
    responde directamente sin usar el tool fetch.
    
    Responde SIEMPRE en español.""",
    servers=["server-fetch"],
    model="generic.hf.co/mradermacher/II-Search-4B-i1-GGUF:Q6_K",
    request_params=RequestParams(
        maxTokens=32768,
        temperature=0.6
    )
)
async def main():
    async with fast.run() as agent:
        print("=" * 80)
        print("🔍 AGENTE DE BÚSQUEDA WEB CON MCP FETCH")
        print("=" * 80)
        print()
        print("🤖 Modelo: II-Search-4B-i1 (optimizado para búsqueda)")
        print("🌐 Servidor MCP: server-fetch (búsqueda web)")
        print()
        print("💡 El agente puede buscar información en internet cuando lo necesite.")
        print("   Usa el tool 'fetch' del servidor MCP automáticamente.")
        print()
        print("=" * 80)
        print()
        
        await agent.interactive()

if __name__ == "__main__":
    asyncio.run(main())
