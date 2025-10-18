"""
Ejemplo 7: Configuración de Parámetros (RequestParams)
Demuestra cómo usar maxTokens, temperature y otros parámetros
"""

import asyncio
from mcp_agent import FastAgent, RequestParams

fast = FastAgent("Configuración de Parámetros")

@fast.agent(
    "escritor_detallado",
    instruction="Genera historias largas y detalladas con descripciones ricas",
    request_params=RequestParams(
        maxTokens=8192,      # ✅ Permitir respuestas largas
        temperature=0.9      # ✅ Muy creativo
    )
)
@fast.agent(
    "analizador_preciso",
    instruction="Analiza textos de forma precisa y estructurada",
    request_params=RequestParams(
        maxTokens=4096,      # ✅ Análisis detallado
        temperature=0.2      # ✅ Muy preciso
    )
)
@fast.agent(
    "resumidor_conciso",
    instruction="Resume en máximo 2 oraciones",
    request_params=RequestParams(
        maxTokens=256,       # ✅ Respuestas muy cortas
        temperature=0.1      # ✅ Ultra preciso
    )
)
async def main():
    async with fast.run() as agent:
        print("\n" + "="*60)
        print("DEMO: Configuración de Parámetros")
        print("="*60 + "\n")
        
        # 1. Escritor con muchos tokens y alta creatividad
        print("1️⃣  ESCRITOR DETALLADO (maxTokens=8192, temperature=0.9)")
        print("-"*60)
        historia = await agent.escritor_detallado.send(
            "Escribe una historia épica sobre un dragón y un caballero"
        )
        print(f"Longitud: ~{len(historia)} caracteres\n")
        
        # 2. Analizador preciso
        print("\n2️⃣  ANALIZADOR PRECISO (maxTokens=4096, temperature=0.2)")
        print("-"*60)
        analisis = await agent.analizador_preciso.send(
            f"Analiza esta historia y extrae temas principales:\n\n{historia[:500]}..."
        )
        print(f"✅ Análisis completado\n")
        
        # 3. Resumidor conciso
        print("\n3️⃣  RESUMIDOR CONCISO (maxTokens=256, temperature=0.1)")
        print("-"*60)
        resumen = await agent.resumidor_conciso.send(
            f"Resume esta historia en 2 oraciones:\n\n{historia[:500]}..."
        )
        print(f"Resumen: {resumen}\n")
        
        print("\n" + "="*60)
        print("✅ Demo completada - Nota las diferencias en:")
        print("   • Longitud de respuestas (maxTokens)")
        print("   • Creatividad vs precisión (temperature)")
        print("="*60 + "\n")

if __name__ == "__main__":
    asyncio.run(main())
