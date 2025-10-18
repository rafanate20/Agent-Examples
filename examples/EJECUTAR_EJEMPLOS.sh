#!/bin/bash

# Script para ejecutar ejemplos de fast-agent con Ollama
# Uso: ./EJECUTAR_EJEMPLOS.sh [número_de_ejemplo]

VENV_PYTHON="/home/rafanate/Documentos/Development/fast-agent-demo/.venv/bin/python"
EXAMPLES_DIR="/home/rafanate/Documentos/Development/fast-agent-demo/examples"

echo "════════════════════════════════════════════════════════════"
echo "   Ejemplos de Fast-Agent con Ollama"
echo "════════════════════════════════════════════════════════════"
echo ""

if [ -z "$1" ]; then
    echo "Ejemplos disponibles:"
    echo ""
    echo "  1 - Chat Simple (modo interactivo básico)"
    echo "  2 - Encadenamiento (chain workflow)"
    echo "  3 - Procesamiento Paralelo (parallel workflow)"
    echo "  4 - Router Inteligente (routing workflow)"
    echo "  5 - Input Humano (human-in-the-loop)"
    echo "  6 - Múltiples Modelos (comparación de modelos)"
    echo "  7 - RequestParams (configuración de parámetros) ⭐ NUEVO"
    echo ""
    echo "Uso: ./EJECUTAR_EJEMPLOS.sh [1-7]"
    echo "Ejemplo: ./EJECUTAR_EJEMPLOS.sh 2"
    echo ""
    exit 0
fi

case $1 in
    1)
        echo "🚀 Ejecutando: Chat Simple"
        echo ""
        $VENV_PYTHON "$EXAMPLES_DIR/01_simple_chat.py"
        ;;
    2)
        echo "🚀 Ejecutando: Encadenamiento"
        echo ""
        $VENV_PYTHON "$EXAMPLES_DIR/02_chaining.py"
        ;;
    3)
        echo "🚀 Ejecutando: Procesamiento Paralelo"
        echo ""
        $VENV_PYTHON "$EXAMPLES_DIR/03_parallel.py"
        ;;
    4)
        echo "🚀 Ejecutando: Router Inteligente"
        echo ""
        $VENV_PYTHON "$EXAMPLES_DIR/04_router.py"
        ;;
    5)
        echo "🚀 Ejecutando: Input Humano"
        echo ""
        $VENV_PYTHON "$EXAMPLES_DIR/05_human_input.py"
        ;;
    6)
        echo "🚀 Ejecutando: Múltiples Modelos"
        echo ""
        $VENV_PYTHON "$EXAMPLES_DIR/06_multiple_models.py"
        ;;
    7)
        echo "🚀 Ejecutando: RequestParams (Configuración de Parámetros)"
        echo ""
        $VENV_PYTHON "$EXAMPLES_DIR/07_request_params.py"
        ;;
    *)
        echo "❌ Ejemplo no válido. Usa un número del 1 al 7"
        exit 1
        ;;
esac
