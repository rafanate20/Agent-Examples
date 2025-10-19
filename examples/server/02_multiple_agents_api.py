"""
Ejemplo 2: API Multi-Agente con Router
API REST con múltiples agentes especializados y router automático
"""

import re
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Path
from pydantic import BaseModel

from mcp_agent import FastAgent, RequestParams

fast = FastAgent("API Multi-Agente", parse_cli_args=False, quiet=True)

@fast.agent(
    "matematico",
    instruction="""Eres un experto en matemáticas. Resuelve problemas matemáticos,
    explica conceptos y proporciona soluciones paso a paso.""",
    request_params=RequestParams(model="qwen3:30b-a3b", maxTokens=4096, temperature=0.3)
)
@fast.agent(
    "programador",
    instruction="""Eres un experto programador. Ayudas con código, debugging,
    explicaciones de conceptos de programación y mejores prácticas.""",
    request_params=RequestParams(model="qwen3-coder:latest", maxTokens=4096, temperature=0.5)
)
@fast.agent(
    "traductor",
    instruction="""Eres un traductor experto. Traduces textos entre diferentes
    idiomas manteniendo el significado y el tono original.""",
    request_params=RequestParams(model="qwen3:4b-instruct-2507-q8_0", maxTokens=4096, temperature=0.3)
)
@fast.agent(
    "general",
    instruction="""Eres un asistente general que responde preguntas de cultura
    general, proporciona información y mantiene conversaciones sobre temas diversos.""",
    request_params=RequestParams(model="qwen3:4b-thinking-2507-q8_0", maxTokens=8192, temperature=0.7),
    default=True
)
@fast.router(
    name="enrutador",
    agents=["matematico", "programador", "traductor", "general"]
)
async def decorator():
    pass

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with fast.run() as agents:
        app.state.agents = agents
        yield

app = FastAPI(
    title="Fast-Agent Multi-Agente API",
    description="API REST con múltiples agentes especializados y router automático",
    version="1.0.0",
    lifespan=lifespan
)

class ConsultaRequest(BaseModel):
    mensaje: str

class ConsultaResponse(BaseModel):
    respuesta: str
    agente: str
    razonamiento: str | None = None

class AgenteInfo(BaseModel):
    nombre: str
    descripcion: str

@app.get("/")
async def root():
    return {
        "mensaje": "API Multi-Agente con Ollama funcionando",
        "version": "1.0.0",
        "agentes_disponibles": ["matematico", "programador", "traductor", "general"],
        "endpoints": {
            "POST /ask/{agente}": "Consulta a agente específico",
            "POST /auto": "Router decide automáticamente",
            "GET /agents": "Lista de agentes disponibles"
        }
    }

@app.get("/agents")
async def list_agents():
    return {
        "agentes": [
            {
                "nombre": "matematico",
                "descripcion": "Experto en matemáticas y resolución de problemas"
            },
            {
                "nombre": "programador",
                "descripcion": "Experto en programación y desarrollo de software"
            },
            {
                "nombre": "traductor",
                "descripcion": "Experto en traducción de idiomas"
            },
            {
                "nombre": "general",
                "descripcion": "Asistente general para preguntas diversas"
            },
            {
                "nombre": "enrutador",
                "descripcion": "Router automático que selecciona el mejor agente"
            }
        ]
    }

def extraer_razonamiento(texto: str) -> tuple[str, str | None]:
    """Extrae el razonamiento entre etiquetas <think> y retorna (respuesta_limpia, razonamiento)"""
    patron = r'<think>(.*?)</think>'
    match = re.search(patron, texto, re.DOTALL)
    
    if match:
        razonamiento = match.group(1).strip()
        respuesta_limpia = re.sub(patron, '', texto, flags=re.DOTALL).strip()
        return respuesta_limpia, razonamiento
    
    return texto, None

@app.post("/ask/{agente_name}", response_model=ConsultaResponse)
async def ask_agent(
    req: ConsultaRequest,
    agente_name: str = Path(..., description="Nombre del agente")
) -> ConsultaResponse:
    agentes_validos = ["matematico", "programador", "traductor", "general"]
    
    if agente_name not in agentes_validos:
        raise HTTPException(
            status_code=404,
            detail=f"Agente '{agente_name}' no encontrado. Agentes válidos: {agentes_validos}"
        )
    
    try:
        agente = getattr(app.state.agents, agente_name)
        resultado = await agente.send(req.mensaje)
        respuesta, razonamiento = extraer_razonamiento(resultado)
        
        return ConsultaResponse(
            respuesta=respuesta,
            agente=agente_name,
            razonamiento=razonamiento
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/auto", response_model=ConsultaResponse)
async def auto_route(req: ConsultaRequest) -> ConsultaResponse:
    try:
        import json
        
        resultado = await app.state.agents.enrutador.send(req.mensaje)
        
        agente_seleccionado = "enrutador"
        if len(app.state.agents.enrutador.message_history) >= 2:
            router_response = app.state.agents.enrutador.message_history[-1]
            if router_response.role == "assistant" and router_response.content:
                try:
                    routing_data = json.loads(router_response.content[0].text)
                    agente_seleccionado = routing_data.get("agent", "enrutador")
                except (json.JSONDecodeError, IndexError, AttributeError, KeyError):
                    pass
        
        respuesta, razonamiento = extraer_razonamiento(resultado)
        
        return ConsultaResponse(
            respuesta=respuesta,
            agente=agente_seleccionado,
            razonamiento=razonamiento
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
