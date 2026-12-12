# Demo 1 — Chatbot RAG para negocio local ("Café La Esquina")

Asistente que responde preguntas de menú, horarios y FAQ usando
`datos/cafe.txt`. Si la pregunta no está en los datos, responde
"No tengo ese dato, te paso con el equipo" (nunca inventa precios).

## Cómo correrlo local
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Qué falta para publicar (pendiente de Lupo)
- [ ] Clave de API (OpenAI/Claude) en variable de entorno OPENAI_API_KEY
- [x] Probar las 3 preguntas del guion (precio+tarjeta, domingo, fuera de tema) — verificado 1-dic-2026: las 3 responden como en el guion (capuchino $65 + tarjeta; dom 9:00–15:00; fuera de tema → "No tengo ese dato, te paso con el equipo.")
- [ ] Desplegar gratis en Streamlit Community Cloud o Hugging Face Spaces
- [ ] Grabar video de 1 minuto con el guion del txt de demos
- [ ] Pegar link en vivo + repo en perfiles de Workana/Fiverr

Nota: demo con datos ficticios; se entrena con los datos de cada cliente.
Stack: Python + Streamlit + ChromaDB + API de IA.
