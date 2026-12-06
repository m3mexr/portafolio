# Demo 1 — Checklist de despliegue (preparado 3-dic-2026)

Estado verificado: las 3 preguntas del guion pasan localmente
(capuchino $65 + tarjeta; domingo 9:00–15:00; fuera de tema →
"No tengo ese dato, te paso con el equipo").

## Dato importante antes de desplegar
La versión actual de `app.py` corre SIN clave de API: busca en
`datos/cafe.txt` y responde con cita. No necesita OPENAI_API_KEY
para esta demo. Las dependencias `openai` y `chromadb` de
`requirements.txt` no se usan en esta versión; puedes dejarlas
(la instalación tarda más) o quitarlas para un despliegue más
rápido. No subas ninguna clave a GitHub.

## Opción A — Streamlit Community Cloud (recomendada, gratis)
1. Sube esta carpeta a un repo público de GitHub (sin claves).
2. En share.streamlit.io → "New app" → elige repo, rama y
   `app.py` como archivo principal.
3. Deploy. La URL pública queda tipo `https://<app>.streamlit.app`.
4. Prueba en la URL pública las 3 preguntas del guion y anota
   que responden igual que en local.

## Opción B — Hugging Face Spaces
1. Crea un Space con SDK "Streamlit".
2. Sube `app.py`, `requirements.txt` y `datos/cafe.txt`.
3. El Space construye solo; prueba las 3 preguntas.

## Guion del video de 1 minuto (con las 3 preguntas ya verificadas)
- 0:00–0:10 — "Este chatbot responde solo con los datos del negocio;
  si no sabe, no inventa."
- 0:10–0:30 — Pregunta 1 en vivo: capuchino $65 + aceptación de tarjeta.
- 0:30–0:45 — Pregunta 2: horario del domingo 9:00–15:00.
- 0:45–1:00 — Pregunta fuera de tema: muestra el fallback
  "No tengo ese dato, te paso con el equipo" y cierra con
  "Se entrena con los datos de cada cliente."

## Último paso (decisión de Lupo)
- [ ] Elegir plataforma (A o B)
- [ ] Desplegar y probar las 3 preguntas en la URL pública
- [ ] Grabar el video de 1 minuto
- [ ] Pegar link en vivo + repo en Workana/Fiverr
