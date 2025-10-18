#!/bin/bash

API_URL="http://localhost:8000"
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${YELLOW}========================================${NC}"
echo -e "${YELLOW}   Test API Fast-Agent con Ollama${NC}"
echo -e "${YELLOW}========================================${NC}\n"

echo -e "${YELLOW}[1] Verificando estado del servidor...${NC}"
response=$(curl -s -w "\n%{http_code}" "$API_URL/health")
http_code=$(echo "$response" | tail -n 1)
body=$(echo "$response" | sed '$d')

if [ "$http_code" == "200" ]; then
    echo -e "${GREEN}✓ Servidor funcionando${NC}"
    echo "$body" | jq '.'
else
    echo -e "${RED}✗ Servidor no responde (HTTP $http_code)${NC}"
    echo "Asegúrate de que el servidor esté corriendo:"
    echo "  cd examples/server"
    echo "  fastapi dev 01_simple_api.py"
    exit 1
fi

echo -e "\n${YELLOW}[2] Probando endpoint /ask (API Simple)...${NC}"
response=$(curl -s -X POST "$API_URL/ask" \
    -H "Content-Type: application/json" \
    -d '{"mensaje": "¿Qué es la inteligencia artificial?"}')
echo "$response" | jq '.'

echo -e "\n${YELLOW}[3] Probando endpoint raíz...${NC}"
curl -s "$API_URL/" | jq '.'

echo -e "\n${GREEN}========================================${NC}"
echo -e "${GREEN}   Tests completados exitosamente${NC}"
echo -e "${GREEN}========================================${NC}\n"

echo -e "${YELLOW}Ejemplos adicionales de uso:${NC}\n"

echo -e "${YELLOW}# API Simple${NC}"
echo 'curl -X POST http://localhost:8000/ask \'
echo '  -H "Content-Type: application/json" \'
echo '  -d '"'"'{"mensaje": "Explica qué es Python"}'"'"''
echo ""

echo -e "${YELLOW}# API Multi-Agente (si estás usando 02_multiple_agents_api.py)${NC}"
echo 'curl -X POST http://localhost:8000/ask/matematico \'
echo '  -H "Content-Type: application/json" \'
echo '  -d '"'"'{"mensaje": "¿Cuál es la derivada de x^2?"}'"'"''
echo ""

echo -e "${YELLOW}# Router automático${NC}"
echo 'curl -X POST http://localhost:8000/auto \'
echo '  -H "Content-Type: application/json" \'
echo '  -d '"'"'{"mensaje": "Traduce al inglés: Hola mundo"}'"'"''
echo ""

echo -e "${YELLOW}# Streaming (si estás usando 03_streaming_api.py)${NC}"
echo 'curl -X POST http://localhost:8000/stream \'
echo '  -H "Content-Type: application/json" \'
echo '  -d '"'"'{"mensaje": "Explica el concepto de recursión"}'"'"' \'
echo '  -N'
echo ""
