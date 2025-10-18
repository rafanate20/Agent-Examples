"""
Ejemplo 1: API Simple con FastAPI + fast-agent + Ollama
API REST básica que expone un agente conversacional vía HTTP
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from mcp_agent import FastAgent

fast = FastAgent("API Simple con Ollama", parse_cli_args=False, quiet=True)

@fast.agent(
    name="asistente",
    instruction="""Eres un asistente útil y amigable que responde en español.
    Proporciona respuestas claras, concisas y bien estructuradas.""",
    default=True
)
async def decorator():
    pass

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with fast.run() as agents:
        app.state.agents = agents
        yield

app = FastAPI(
    title="Fast-Agent API con Ollama",
    description="API REST que expone agentes de fast-agent usando Ollama",
    version="1.0.0",
    lifespan=lifespan
)

class ConsultaRequest(BaseModel):
    mensaje: str

class ConsultaResponse(BaseModel):
    respuesta: str
    agente: str

@app.get("/")
async def root():
    return {
        "mensaje": "API de Fast-Agent con Ollama funcionando",
        "version": "1.0.0",
        "endpoints": {
            "POST /ask": "Enviar consulta al agente",
            "GET /health": "Verificar estado del servidor"
        }
    }

@app.get("/health")
async def health():
    return {
        "status": "ok",
        "modelo": "generic.qwen3:4b",
        "agente": "asistente"
    }

@app.post("/ask", response_model=ConsultaResponse)
async def ask(req: ConsultaRequest) -> ConsultaResponse:
    try:
        resultado = await app.state.agents.send(req.mensaje)
        return ConsultaResponse(
            respuesta=resultado,
            agente="asistente"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
