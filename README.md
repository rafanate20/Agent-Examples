# Fast Agent Demo con Ollama

Este proyecto contiene un ejemplo funcional de fast-agent usando Ollama como proveedor de LLM.

## ⚠️ Importante: Instalación Correcta

El import correcto para fast-agent es:
```python
from mcp_agent import FastAgent
```

NO uses `from fast_agent import FastAgent` ni `from fast_agent_mcp import FastAgent`

## Requisitos Previos

1. **Ollama instalado y corriendo**: Asegúrate de que Ollama esté ejecutándose en tu servidor
2. **Modelo descargado**: El ejemplo usa `qwen3:4b`. Descárgalo con:
   ```bash
   ollama pull qwen3:4b
   ```

## Instalación

1. **Crear entorno virtual**:
   ```bash
   cd fast-agent-demo
   uv venv
   ```

2. **Instalar fast-agent-mcp**:
   ```bash
   uv pip install fast-agent-mcp
   ```

Eso es todo. El proyecto ya está listo para usarse.

## Estructura del Proyecto

La estructura generada por `fast-agent setup`:

```
fast-agent-demo/
├── pyproject.toml          # Configuración del proyecto y dependencias
├── fastagent.config.yaml   # Configuración de Fast Agent
├── agent.py               # Agente principal
└── fastagent.secrets.yaml # (opcional) Configuración de secretos
```

## Configuración

El archivo `fastagent.config.yaml` está configurado para usar Ollama:

```yaml
# Modelo por defecto - IMPORTANTE: usar formato generic.nombre_modelo
default_model: "generic.qwen3:4b"

# Configuración del proveedor Generic/Ollama
generic:
  api_key: "ollama"  # Valor por defecto para Ollama
  base_url: "http://172.16.100.104:11434/v1"  # Endpoint compatible OpenAI
```

**⚠️ Punto clave**: Los modelos de Ollama deben especificarse con el prefijo `generic.` seguido del nombre del modelo. Ejemplo: `generic.qwen3:4b`, `generic.llama3.2:latest`

## Uso

### Ejecución Básica

```bash
# Modo interactivo (el agente esperará tus mensajes)
.venv/bin/python agent.py

# O usar el wrapper de uv
uv run agent.py

# Enviar un mensaje directo
.venv/bin/python agent.py --message "¿Cuál es la capital de Francia?"

# Modo silencioso (solo muestra la respuesta final)
.venv/bin/python agent.py --quiet --message "Hola"
```

### Cambiar de Modelo

```bash
# Usar otro modelo de Ollama (recuerda el prefijo generic.)
.venv/bin/python agent.py --model generic.llama3.2:latest

# Usar otro modelo que tengas instalado
.venv/bin/python agent.py --model generic.mistral:latest
```

## Modelos Disponibles

Puedes usar cualquier modelo que tengas descargado en Ollama. Ejemplos:

- `generic.qwen3:4b` (configurado por defecto)
- `generic.llama3.2:latest`
- `generic.mistral:latest`
- `generic.codellama:latest`

Para ver los modelos disponibles:
```bash
ollama list
```

## Solución de Problemas

### Error: "Connection refused"

Verifica que Ollama esté corriendo:
```bash
curl http://172.16.100.104:11434/api/version
```

### Error: "Model not found"

Descarga el modelo:
```bash
ollama pull qwen3:4b
```

### Error: "Unknown model or provider"

Asegúrate de usar el prefijo `generic.` para modelos de Ollama:
```bash
# ✅ Correcto
.venv/bin/python agent.py --model generic.qwen3:4b

# ❌ Incorrecto
.venv/bin/python agent.py --model qwen3:4b
```

### Cambiar la URL de Ollama

Si Ollama está en otra dirección, edita `fastagent.config.yaml`:
```yaml
generic:
  base_url: "http://localhost:11434/v1"  # Cambia esta línea
```

## Comandos Interactivos

Cuando el agente está en modo interactivo, puedes usar:

- `stop` o `exit` - Salir del agente
- `@agent_name` - Cambiar de agente (si tienes múltiples)
- `/prompts` - Ver prompts de MCP disponibles
- `/mcp` - Ver información de servidores MCP
- `***SAVE_HISTORY <archivo>` - Guardar el historial de conversación

## Próximos Pasos

1. **Agregar servidores MCP**: Configura servidores MCP en `fastagent.config.yaml`
2. **Crear workflows**: Define chains, routers, u orchestrators
3. **Experimentar con modelos**: Prueba diferentes modelos de Ollama
4. **Structured outputs**: Usa el método `structured()` para respuestas tipadas

## Referencias

- [Documentación de fast-agent](https://fast-agent.ai)
- [Repositorio de fast-agent](https://github.com/evalstate/fast-agent)
- [Documentación de Ollama](https://github.com/ollama/ollama)
- [Compatibilidad OpenAI de Ollama](https://github.com/ollama/ollama/blob/main/docs/openai.md)