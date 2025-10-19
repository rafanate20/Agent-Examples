# Ejemplos de Fast-Agent con Ollama

Esta carpeta contiene ejemplos progresivos de uso de fast-agent con Ollama, desde conceptos básicos hasta workflows avanzados.

## 📋 Lista de Ejemplos

### 1. Chat Simple (`01_simple_chat.py`)
**Concepto**: Agente básico de conversación
**Descripción**: Un agente simple que responde preguntas en modo interactivo.

```bash
cd /home/rafanate/Documentos/Development/fast-agent-demo
.venv/bin/python examples/01_simple_chat.py
```

**Qué aprenderás**:
- Crear un agente básico
- Usar modo interactivo
- Configurar instrucciones del sistema

---

### 2. Encadenamiento (`02_chaining.py`)
**Concepto**: Chain Workflow
**Descripción**: Dos agentes trabajan en secuencia - uno genera una historia y otro la resume.

```bash
.venv/bin/python examples/02_chaining.py
```

**Qué aprenderás**:
- Crear múltiples agentes
- Encadenar agentes con `@fast.chain()`
- Pasar datos entre agentes

---

### 3. Procesamiento Paralelo (`03_parallel.py`)
**Concepto**: Parallel Workflow (Fan-out/Fan-in)
**Descripción**: Múltiples agentes analizan un texto desde diferentes perspectivas simultáneamente, y un cuarto agente compila los resultados.

```bash
.venv/bin/python examples/03_parallel.py
```

**Qué aprenderás**:
- Ejecutar agentes en paralelo
- Usar `@fast.parallel()` con fan-out y fan-in
- Compilar resultados de múltiples agentes

---

### 4. Router Inteligente (`04_router.py`)
**Concepto**: Router Workflow
**Descripción**: Un agente router decide automáticamente a qué agente especializado enviar cada consulta (matemático, programador, traductor, o general).

```bash
.venv/bin/python examples/04_router.py
```

**Qué aprenderás**:
- Crear un sistema de routing inteligente
- Definir agentes especializados
- Delegar tareas automáticamente

---

### 5. Input Humano (`05_human_input.py`)
**Concepto**: Human-in-the-Loop
**Descripción**: El agente puede solicitar información adicional al usuario cuando la necesita.

```bash
.venv/bin/python examples/05_human_input.py
```

**Qué aprenderás**:
- Habilitar human input con `human_input=True`
- Cuándo el agente solicita información adicional
- Interacción dinámica con el usuario

---

### 6. Múltiples Modelos (`06_multiple_models.py`)
**Concepto**: Model Selection
**Descripción**: Compara respuestas de diferentes modelos de Ollama para la misma pregunta.

```bash
.venv/bin/python examples/06_multiple_models.py
```

**Qué aprenderás**:
- Usar diferentes modelos en diferentes agentes
- Comparar outputs de modelos
- Especificar modelos con el parámetro `model=`

---

### 8. Análisis de Imágenes (`08_vision_analysis.py`)
**Concepto**: Vision Models
**Descripción**: Usa un modelo de visión (qwen2.5vl:latest) para analizar todas las imágenes en `assets/img/`, describiendo su contenido, colores y composición.

```bash
.venv/bin/python examples/08_vision_analysis.py
```

**Qué aprenderás**:
- Usar modelos de visión multimodal
- Pasar imágenes a agentes con `Prompt.user()`
- Procesar archivos locales con Path
- Análisis detallado imagen por imagen

---

### 9. Búsqueda Web con MCP (`09_vision_analysis_mcp.py`)
**Concepto**: MCP Fetch Server + Web Search
**Descripción**: Agente inteligente que usa el servidor MCP fetch para buscar información en internet automáticamente cuando detecta solicitudes del usuario. Usa el modelo II-Search-4B optimizado para búsqueda.

```bash
.venv/bin/python examples/09_web_search_mcp_agent.py
```

**Qué aprenderás**:
- Configurar MCP fetch server para acceso web
- Usar modelos optimizados para búsqueda (II-Search-4B)
- Detección automática de necesidad de búsqueda web
- Tool calling con fetch (URLs, Wikipedia, etc.)
- Modo interactivo con búsqueda inteligente

**Ejemplo de uso**:
```
> ¿Qué es MCP (Model Context Protocol)?
[El agente busca automáticamente en Wikipedia y responde]

> ¿Cuál es la población de Tokio?
[El agente busca y proporciona información actualizada]
```

---

## 🚀 Requisitos

Todos los ejemplos usan el servidor Ollama configurado en `fastagent.config.yaml`. 

### Modelos Necesarios

Asegúrate de tener estos modelos descargados:

```bash
# Para todos los ejemplos excepto 6, 8 y 9
ollama pull qwen3:4b

# Adicional para el ejemplo 6
ollama pull llama3.2:latest

# Adicional para el ejemplo 8 (visión)
ollama pull qwen2.5vl:latest

# Adicional para el ejemplo 9 (búsqueda web)
ollama pull hf.co/mradermacher/II-Search-4B-i1-GGUF:Q6_K
```

### Verificar Modelos Disponibles

```bash
ollama list
```

---

## 💡 Conceptos por Ejemplo

| Ejemplo | Workflow | Complejidad | Concepto Clave |
|---------|----------|-------------|----------------|
| 1 | Simple | ⭐ | Agente básico, modo interactivo |
| 2 | Chain | ⭐⭐ | Secuencia de agentes |
| 3 | Parallel | ⭐⭐⭐ | Procesamiento paralelo, fan-out/fan-in |
| 4 | Router | ⭐⭐⭐ | Routing inteligente, especialización |
| 5 | Human Input | ⭐⭐ | Human-in-the-loop |
| 6 | Multi-Model | ⭐⭐ | Comparación de modelos |
| 8 | Vision | ⭐⭐ | Análisis de imágenes, modelos multimodal |
| 9 | Web Search | ⭐⭐⭐ | MCP fetch server, búsqueda web, tool calling |

---

## 🌐 Ejemplos de API Server

### API con FastAPI (`server/`)

Ejemplos de integración de fast-agent con **FastAPI** para crear APIs REST.

```bash
cd examples/server
uv pip install -r requirements.txt
fastapi dev 01_simple_api.py
```

**Ejemplos incluidos**:
- **01_simple_api.py** - API básica con un agente
- **02_multiple_agents_api.py** - API con múltiples agentes y router
- **03_streaming_api.py** - API con streaming (Server-Sent Events)

📖 Ver [server/README.md](server/README.md) para documentación completa.

---

## 🎯 Próximos Pasos

Después de probar estos ejemplos:

1. **Modifica las instrucciones** de los agentes para ver cómo cambia el comportamiento
2. **Combina workflows** - por ejemplo, un router que use chains
3. **Agrega MCP Servers** para dar herramientas a tus agentes (ver ejemplo 9)
4. **Experimenta con diferentes modelos** de Ollama (texto, visión, búsqueda)
5. **Prueba modelos de visión** con tus propias imágenes
6. **Crea agentes con acceso web** usando MCP fetch server

---

## 📖 Documentación Adicional

- [Fast-Agent Documentation](https://fast-agent.ai)
- [Building Effective Agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents)
- [Ollama Models](https://ollama.com/library)

---

## 🐛 Troubleshooting

### "Connection refused"
```bash
# Verifica que Ollama está corriendo
curl http://172.16.100.104:11434/api/version
```

### "Model not found"
```bash
# Descarga el modelo necesario
ollama pull qwen3:4b
```

### "Unknown model or provider"
Recuerda usar el prefijo `generic.` para modelos de Ollama:
```python
model="generic.qwen3:4b"  # ✅ Correcto
model="qwen3:4b"          # ❌ Incorrecto
```
