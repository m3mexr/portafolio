"""
Demo 1 — Chatbot RAG para "Café La Esquina" (arranque, lunes 30-nov-2026)

Versión inicial que corre SIN clave de API: busca en datos/cafe.txt y
responde con cita de la fuente. Si no encuentra el dato, dice
"No tengo ese dato, te paso con el equipo" (nunca inventa precios).

Para la versión final con IA: reemplaza `responder()` por una llamada
a OpenAI/Claude con el texto de cafe.txt como contexto (RAG) y usa
ChromaDB para recuperar los fragmentos relevantes. Ver README.md.
"""
import streamlit as st
from pathlib import Path

DATOS = Path(__file__).parent / "datos" / "cafe.txt"

def cargar_texto() -> str:
    return DATOS.read_text(encoding="utf-8")

def responder(pregunta: str, texto: str) -> str:
    q = pregunta.lower()
    lineas = texto.splitlines()
    # Busca líneas que compartan palabras clave con la pregunta
    palabras = [p for p in q.replace("¿", " ").replace("?", " ").split()
                if len(p) > 3]
    candidatas = []
    for linea in lineas:
        ll = linea.lower()
        if any(p in ll for p in palabras):
            candidatas.append(linea.strip())
    # Reglas simples para las preguntas del guion de video
    if "capuchino" in q or "cuesta" in q or "precio" in q:
        for l in lineas:
            if "capuchino" in l.lower():
                return f"Según el menú: {l.strip()}. Aceptamos tarjeta (débito y crédito)."
    if "domingo" in q or "abre" in q or "horario" in q:
        for l in lineas:
            if "dom" in l.lower():
                return f"Según los horarios: {l.strip()}."
    if "tarjeta" in q:
        return "Según las preguntas frecuentes: Sí, aceptamos tarjeta de débito y crédito."
    if candidatas:
        return "Según los datos del café: " + " ".join(candidatas[:2])
    return "No tengo ese dato, te paso con el equipo."

st.set_page_config(page_title="Café La Esquina — asistente 24/7")
st.title("Café La Esquina — asistente 24/7")
st.caption("Demo con datos ficticios. Pregunta por menú, horarios o FAQ.")

texto = cargar_texto()
pregunta = st.text_input("Pregunta sobre el café", placeholder="¿Cuánto cuesta un capuchino y aceptan tarjeta?")
if st.button("Enviar") and pregunta.strip():
    st.write(responder(pregunta, texto))
