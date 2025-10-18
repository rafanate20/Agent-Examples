"""
Ejemplo 3: Procesamiento Paralelo
Múltiples agentes analizan el mismo texto desde diferentes perspectivas
"""

import asyncio
from mcp_agent import FastAgent

fast = FastAgent("Análisis Paralelo")

@fast.agent(
    "corrector",
    instruction="""Eres un corrector de estilo. Analiza textos para identificar 
    errores gramaticales, ortográficos y problemas de redacción. 
    Proporciona retroalimentación constructiva."""
)
@fast.agent(
    "analizador_tono",
    instruction="""Eres un experto en análisis de tono y estilo. Evalúa el tono 
    del texto (formal, informal, técnico, emocional, etc.) y su efectividad 
    para la audiencia objetivo."""
)
@fast.agent(
    "verificador_claridad",
    instruction="""Eres un experto en claridad comunicativa. Evalúa si el mensaje 
    es claro, directo y fácil de entender. Identifica frases confusas o ambiguas."""
)
@fast.agent(
    "compilador",
    instruction="""Compila los análisis del corrector, analizador de tono y 
    verificador de claridad en un reporte unificado. Proporciona una calificación 
    general y recomendaciones priorizadas."""
)
@fast.parallel(
    name="analisis_completo",
    fan_out=["corrector", "analizador_tono", "verificador_claridad"],
    fan_in="compilador"
)
async def main():
    texto_ejemplo = """
    Hola, este es un texto de prueba para analizar. El objetivo es ver como
    los diferentes agentes pueden trabajar en paralelo para proporcionar
    un analisis comprehensivo del texto desde multiples perspectivas.
    """
    
    async with fast.run() as agent:
        print("\n📊 Analizando texto desde múltiples perspectivas...\n")
        resultado = await agent.analisis_completo.send(texto_ejemplo)
        print(f"\n✅ Reporte compilado:\n{resultado}\n")

if __name__ == "__main__":
    asyncio.run(main())
