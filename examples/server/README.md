# 🌐 Ejemplos de API Server con FastAPI + fast-agent + Ollama

API REST que expone agentes de **fast-agent** vía HTTP usando **FastAPI** y **Ollama** como backend de LLM.

---

## 📁 Estructura

```
examples/server/
├── 01_simple_api.py              # API básica con un agente
├── 02_multiple_agents_api.py     # API con múltiples agentes especializados
├── 03_streaming_api.py           # API con streaming (SSE)
├── requirements.txt              # Dependencias adicionales
├── test_api.sh                   # Script de pruebas
└── README.md                     # Esta documentación
```

---

## 🚀 Instalación

### 1. Instalar Dependencias

```bash
cd /home/rafanate/Documentos/Development/fast-agent-demo
uv pip install -r examples/server/requirements.txt
```

O directamente:

```bash
uv pip install "fastapi[standard]"
```

### 2. Verificar Ollama

Asegúrate de que Ollama esté corriendo y con el modelo descargado:

```bash
curl http://172.16.100.104:11434/api/version
ollama pull qwen3:4b
```

---

## 💻 Ejecutar los Servidores

### Ejemplo 1: API Simple

```bash
cd examples/server
fastapi dev 01_simple_api.py
```

Servidor disponible en: **http://localhost:8000**

**Endpoints**:
- `GET /` - Información del API
- `GET /health` - Estado del servidor
- `POST /ask` - Enviar consulta al agente

### Ejemplo 2: API Multi-Agente

```bash
cd examples/server
fastapi dev 02_multiple_agents_api.py
```

**Agentes disponibles**:
- `matematico` - Experto en matemáticas
- `programador` - Experto en programación
- `traductor` - Experto en traducción
- `general` - Asistente general
- `enrutador` - Router automático

**Endpoints**:
- `GET /agents` - Lista de agentes disponibles
- `POST /ask/{agente_name}` - Consulta a agente específico
- `POST /auto` - Router decide automáticamente

### Ejemplo 3: API con Streaming

```bash
cd examples/server
fastapi dev 03_streaming_api.py
```

**Endpoints**:
- `POST /ask` - Respuesta completa
- `POST /stream` - Respuesta en streaming (SSE)

---

## 🧪 Probar los Endpoints

### Usando el Script de Pruebas

```bash
cd examples/server
./test_api.sh
```

### Usando curl Directamente

#### API Simple

```bash
# Consulta básica
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"mensaje": "¿Qué es la inteligencia artificial?"}'

# Verificar estado
curl http://localhost:8000/health
```

#### API Multi-Agente

```bash
# Agente matemático
curl -X POST http://localhost:8000/ask/matematico \
  -H "Content-Type: application/json" \
  -d '{"mensaje": "¿Cuál es la derivada de x^2?"}'

# Agente programador
curl -X POST http://localhost:8000/ask/programador \
  -H "Content-Type: application/json" \
  -d '{"mensaje": "¿Cómo implemento quicksort en Python?"}'

# Router automático
curl -X POST http://localhost:8000/auto \
  -H "Content-Type: application/json" \
  -d '{"mensaje": "Traduce al inglés: Hola mundo"}'

# Lista de agentes
curl http://localhost:8000/agents
```

#### API con Streaming

```bash
# Respuesta completa
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"mensaje": "Explica qué es Python"}'

# Respuesta en streaming
curl -X POST http://localhost:8000/stream \
  -H "Content-Type: application/json" \
  -d '{"mensaje": "Explica el concepto de recursión"}' \
  -N
```

### Usando httpie (Alternativa)

```bash
# Instalar httpie
pip install httpie

# Consulta simple
http POST http://localhost:8000/ask mensaje="¿Qué es Python?"

# Multi-agente
http POST http://localhost:8000/ask/matematico mensaje="Explica el teorema de Pitágoras"
```

---

## 📖 Documentación Interactiva

FastAPI genera documentación automática:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## 🏗️ Arquitectura

### Componente Principal: Lifecycle Management

```python
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with fast.run() as agents:
        app.state.agents = agents
        yield

app = FastAPI(lifespan=lifespan)
```

**¿Por qué este patrón?**
- ✅ Los agentes se inicializan una sola vez al arrancar
- ✅ Se mantienen activos durante toda la vida del servidor
- ✅ Se limpian correctamente al apagar el servidor

### Configuración de FastAgent

```python
fast = FastAgent("Nombre", parse_cli_args=False, quiet=True)
```

**Importante**:
- `parse_cli_args=False` - Evita conflictos con uvicorn
- `quiet=True` - Reduce el logging en modo servidor

---

## 🔧 Modelos Pydantic

### Request

```python
class ConsultaRequest(BaseModel):
    mensaje: str
```

### Response

```python
class ConsultaResponse(BaseModel):
    respuesta: str
    agente: str
```

---

## 🎯 Características Avanzadas

### 1. Streaming con Server-Sent Events (SSE)

El ejemplo `03_streaming_api.py` implementa streaming real usando SSE:

```python
async def generate_stream(mensaje: str):
    resultado = await app.state.agents.send(mensaje)
    palabras = resultado.split()
    for palabra in palabras:
        yield f"data: {json.dumps({'contenido': palabra})}\n\n"
```

**Formato de eventos**:
```json
data: {"tipo": "chunk", "contenido": "palabra ", "indice": 0}
data: {"tipo": "chunk", "contenido": "otra ", "indice": 1}
data: {"tipo": "fin", "mensaje": "Streaming completado"}
```

### 2. Router Inteligente

El agente router analiza automáticamente la consulta y decide a qué especialista enviarla:

```python
@fast.router(
    name="enrutador",
    agents=["matematico", "programador", "traductor", "general"]
)
```

### 3. Configuración por Agente

Cada agente puede tener su propia configuración:

```python
@fast.agent(
    "matematico",
    instruction="...",
    request_params=RequestParams(
        maxTokens=4096,
        temperature=0.3
    )
)
```

---

## 🔗 Integración con Ollama

### Configuración Automática

Los ejemplos usan la configuración global de `fastagent.config.yaml`:

```yaml
default_model: "generic.qwen3:4b"

generic:
  api_key: "ollama"
  base_url: "http://172.16.100.104:11434/v1"
```

### Sin Cambios Necesarios

✅ Los ejemplos funcionan **sin modificar** la configuración existente  
✅ Compatible con todos los modelos de Ollama  
✅ Usa el prefijo `generic.` automáticamente  

---

## 🚨 Troubleshooting

### Error: "Connection refused"

```bash
# Verificar que Ollama esté corriendo
curl http://172.16.100.104:11434/api/version

# Si no responde, iniciar Ollama
ollama serve
```

### Error: "Model not found"

```bash
# Descargar el modelo
ollama pull qwen3:4b

# Verificar modelos instalados
ollama list
```

### Error: "Address already in use"

```bash
# El puerto 8000 está ocupado, usar otro puerto
fastapi dev 01_simple_api.py --port 8001
```

### Error: "ModuleNotFoundError: fastapi"

```bash
# Instalar FastAPI
uv pip install "fastapi[standard]"
```

### Streaming no funciona en el navegador

Asegúrate de usar `EventSource` en JavaScript:

```javascript
const eventSource = new EventSource('http://localhost:8000/stream');
eventSource.onmessage = (event) => {
    const data = JSON.parse(event.data);
    console.log(data);
};
```

---

## 📊 Comparación de Ejemplos

| Ejemplo | Agentes | Streaming | Router | Complejidad |
|---------|---------|-----------|--------|-------------|
| 01_simple_api.py | 1 | ❌ | ❌ | ⭐ |
| 02_multiple_agents_api.py | 4 | ❌ | ✅ | ⭐⭐⭐ |
| 03_streaming_api.py | 1 | ✅ | ❌ | ⭐⭐ |

---

## 🎨 Ejemplos de Integración

### Frontend con Fetch API

```javascript
async function consultarAgente(mensaje) {
    const response = await fetch('http://localhost:8000/ask', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({mensaje: mensaje})
    });
    const data = await response.json();
    console.log(data.respuesta);
}
```

### Python Client

```python
import requests

def consultar(mensaje):
    response = requests.post(
        'http://localhost:8000/ask',
        json={'mensaje': mensaje}
    )
    return response.json()

resultado = consultar("¿Qué es la IA?")
print(resultado['respuesta'])
```

---

## 🎯 Próximos Pasos

1. ✅ Probar todos los ejemplos con el script de testing
2. 🔧 Modificar instrucciones de agentes según tus necesidades
3. 🚀 Agregar autenticación (JWT, API Keys)
4. 📊 Agregar logging y métricas
5. 🐳 Dockerizar la aplicación
6. ☁️ Desplegar en producción (Railway, Render, etc.)

---

## 🔗 Referencias

- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [Fast-Agent Documentation](https://fast-agent.ai)
- [Ollama Documentation](https://github.com/ollama/ollama)
- [Server-Sent Events (SSE)](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)

---

## 📝 Notas

- ⚠️ Estos ejemplos son para **desarrollo**, no para producción
- 🔒 Agrega autenticación antes de exponer públicamente
- 📊 Considera rate limiting para evitar abuso
- 🐛 Usa logging apropiado para debugging
- 🚀 Para producción, usa `uvicorn` directamente:

```bash
uvicorn 01_simple_api:app --host 0.0.0.0 --port 8000 --workers 4
```

---

**¿Preguntas?** Revisa la documentación principal en [../README.md](../README.md)
