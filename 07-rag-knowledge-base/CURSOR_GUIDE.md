# Guía Cursor — 07 RAG Knowledge Base

## Paso 1 — Retrieval por reglas
Pega en Cursor Composer:
```
En 07-rag-knowledge-base, crea rag.py que lea todos los .txt de docs/, divida en fragmentos, y responda una pregunta buscando el fragmento con más palabras en común. Devuelve la respuesta con cita del archivo. Si no hay coincidencia, responde "No tengo ese dato en la base de conocimiento". Sin clave de API ni dependencias externas.
```

## Paso 2 — Tests
```
Agrega test_rag.py con los 3 casos del README y haz que pasen.
```

## Paso 3 — RAG real (opcional)
```
Reemplaza el retrieval por embeddings (ChromaDB + pgvector) y un LLM con clave del cliente, manteniendo la misma interfaz y el mismo fallback.
```
