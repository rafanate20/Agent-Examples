"""
Ejemplo 8: Análisis de Imágenes con Modelo de Visión
Usa el servidor MCP filesystem para acceder a imágenes en assets/img/
y analiza cada imagen usando el modelo qwen2.5vl:latest
"""

import asyncio
from pathlib import Path
from mcp_agent import FastAgent, RequestParams
from mcp_agent.core.prompt import Prompt

fast = FastAgent("Analizador de Imágenes", parse_cli_args=False)

@fast.agent(
    name="vision_analyzer",
    instruction="""Eres un experto en análisis de imágenes. Describe en detalle:
    - Qué objetos y elementos visuales hay en la imagen
    - Los colores predominantes y la composición
    - El contexto o escena que representa
    - Cualquier texto visible en la imagen
    Responde siempre en español de forma clara y estructurada.""",
    model="generic.qwen2.5vl:latest",
    request_params=RequestParams(
        maxTokens=8192,
        temperature=0.6
    )
)
async def main():
    async with fast.run() as agent:
        print("=" * 80)
        print("🔍 ANÁLISIS DE IMÁGENES CON MODELO DE VISIÓN")
        print("=" * 80)
        print()
        
        img_dir = Path("assets/img")
        images = sorted(img_dir.glob("*.webp"))
        
        if not images:
            print(f"❌ No se encontraron imágenes en {img_dir}")
            return
        
        print(f"📁 Directorio: {img_dir.absolute()}")
        print(f"🖼️  Imágenes encontradas: {len(images)}")
        print()
        
        for i, img_path in enumerate(images, 1):
            print(f"{'─' * 80}")
            print(f"📷 Imagen {i}/{len(images)}: {img_path.name}")
            print(f"{'─' * 80}")
            
            try:
                response = await agent.send(
                    Prompt.user(
                        "Analiza esta imagen y describe en detalle qué contiene:",
                        img_path
                    )
                )
                
                print(f"\n📝 Análisis:\n{response}\n")
                
            except Exception as e:
                print(f"❌ Error al analizar {img_path.name}: {e}\n")
        
        print("=" * 80)
        print("✅ Análisis completado")
        print("=" * 80)

if __name__ == "__main__":
    asyncio.run(main())
