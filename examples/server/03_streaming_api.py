"""
Ejemplo 3: API con Streaming
API REST con respuestas en streaming usando Server-Sent Events (SSE)
"""

from contextlib import asynccontextmanager
import json

from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from mcp_agent import FastAgent, RequestParams

fast = FastAgent("API con Streaming", parse_cli_args=False, quiet=True)

@fast.agent(
    name="asistente",
    instruction="""Eres un asistente útil y amigable que responde en español.
    Proporciona respuestas claras, concisas y bien estructuradas.""",
    request_params=RequestParams(maxTokens=4096, temperature=0.7),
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
    title="Fast-Agent Streaming API",
    description="API REST con soporte para streaming de respuestas (SSE)",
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
        "mensaje": "API con Streaming funcionando",
        "version": "1.0.0",
        "endpoints": {
            "POST /ask": "Respuesta completa (sin streaming)",
            "POST /stream": "Respuesta en streaming (SSE)",
            "GET /health": "Estado del servidor"
        }
    }

@app.get("/health")
async def health():
    return {
        "status": "ok",
        "modelo": "generic.qwen3:4b",
        "streaming": "enabled"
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

async def generate_stream(mensaje: str):
    try:
        resultado = await app.state.agents.send(mensaje)
        
        palabras = resultado.split()
        for i, palabra in enumerate(palabras):
            chunk = {
                "tipo": "chunk",
                "contenido": palabra + " ",
                "indice": i,
                "total": len(palabras)
            }
            yield f"data: {json.dumps(chunk, ensure_ascii=False)}\n\n"
        
        final = {
            "tipo": "fin",
            "mensaje": "Streaming completado",
            "total_palabras": len(palabras)
        }
        yield f"data: {json.dumps(final, ensure_ascii=False)}\n\n"
        
    except Exception as e:
        error = {
            "tipo": "error",
            "mensaje": str(e)
        }
        yield f"data: {json.dumps(error, ensure_ascii=False)}\n\n"

@app.post("/stream")
async def stream(req: ConsultaRequest):
    return StreamingResponse(
        generate_stream(req.mensaje),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )
