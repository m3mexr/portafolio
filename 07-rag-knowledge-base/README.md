# 07 — Base de conocimiento RAG interna

## Problema
El equipo busca lo mismo en 10,000 documentos, PDFs y chats: "¿cuál es la política de devoluciones?", "¿cuánto cuesta X?".

## Qué hace esta demo
Responde solo con citas de los documentos en `docs/` (retrieval por palabras clave, sin clave de API). Si no está en los docs, dice "No tengo ese dato en la base de conocimiento" y nunca inventa.

## Stack
Python 3.10+ (solo librería estándar).

## Cómo correr la demo
```bash
cd 07-rag-knowledge-base
python3 test_rag.py
python3 rag.py "¿Cuál es la política de devoluciones?"
```

## Casos de prueba
- Pregunta sobre devoluciones → responde con cita de `docs/politicas.txt`.
- Pregunta sobre horarios → responde con cita de `docs/horarios.txt`.
- Pregunta fuera de tema → fallback, sin inventar.

## Precio de referencia
$6,000–$12,000 MXN setup (según volumen de docs) + mantenimiento. Precio cerrado, 50% de anticipo.

## Qué NO prometer
- No prometer 100% de precisión en retrieval sin medirla con preguntas reales del cliente.
- No prometer que lee PDFs escaneados sin OCR.
- No prometer respuestas sin citar la fuente.
