# Portafolio Freelance IA — Lupo

Desarrollador de sistemas (México) que usa IA para desarrollar. Portafolio de 10 proyectos
demandados en Workana / Upwork / Fiverr en 2026, todos con starter funcional sin clave de API.
Ábrelos en **Cursor** y sigue cada `CURSOR_GUIDE.md`.

## Los 10 proyectos

| # | Proyecto | Demanda 2026 | Precio ref. MXN | Carpeta |
|---|----------|--------------|-----------------|---------|
| 1 | Chatbot RAG para negocio local (WhatsApp) | Workana: chatbots WhatsApp, 94–196 bids; Upwork chatbot +71% | $2,500–$4,000 | [01-chatbot-rag-whatsapp](01-chatbot-rag-whatsapp/) |
| 2 | Automatización de cotizaciones con n8n | Workana: n8n + agentes RAG; Fiverr n8n +125% | $3,000–$5,000 | [02-automatizacion-cotizaciones-n8n](02-automatizacion-cotizaciones-n8n/) |
| 3 | Landing inteligente + clasificador de leads | Workana: landings simples 48 h; Fiverr vibe coding +61% | $2,000–$3,500 | [03-landing-leads-ia](03-landing-leads-ia/) |
| 4 | Pipeline YouTube faceless con IA | Fiverr: YouTube faceless +239%, AI video +329% (Upwork) | $4,000–$8,000 setup / $800–$1,500 por video | [04-youtube-faceless-pipeline](04-youtube-faceless-pipeline/) |
| 5 | Clasificación de correo con IA | Upwork: email automation $500–$5,000+ USD | $3,000–$6,000 | [05-email-triage-ia](05-email-triage-ia/) |
| 6 | CRM de leads con IA (lead scoring) | Upwork: CRM+IA $2,000–$10,000 USD | $4,000–$7,000 | [06-crm-leads-ia](06-crm-leads-ia/) |
| 7 | Base de conocimiento RAG interna | Upwork: RAG $1,500–$8,000 USD | $6,000–$12,000 | [07-rag-knowledge-base](07-rag-knowledge-base/) |
| 8 | Agente de voz con IA (reservas) | Fiverr: AI voice agents +49% | $5,000–$10,000 | [08-ai-voice-agent](08-ai-voice-agent/) |
| 9 | Migración Zapier/Make → n8n | Upwork: migración $500–$2,000 USD; n8n 16.1% de ofertas | $500–$2,000 USD | [09-migracion-zapier-n8n](09-migracion-zapier-n8n/) |
| 10 | MVP web app (dashboard SaaS) | Fiverr: Claude Code +938%, vibe coding +61% | $8,000–$20,000 | [10-mvp-web-app](10-mvp-web-app/) |

Precios: referencia del portafolio, no tarifa confirmada. Siempre precio cerrado por escrito y 50% de anticipo.

## Cómo usarlo
1. Abre la carpeta en Cursor.
2. En cada proyecto, sigue `CURSOR_GUIDE.md` (prompts listos para Composer).
3. Corre el test del proyecto (ver abajo) antes de grabar el video de 1 minuto.
4. Despliega el demo, graba el video y pega link + repo en Workana / Fiverr / Upwork.

## Tests (sin clave de API)
```bash
python3 05-email-triage-ia/test_clasificador.py
python3 06-crm-leads-ia/test_crm.py
python3 07-rag-knowledge-base/test_rag.py
python3 08-ai-voice-agent/test_agente.py
python3 09-migracion-zapier-n8n/test_ahorro.py
node 10-mvp-web-app/test-logic.js
# Demos 1-4: ver sus README / test-pipeline.py / test-clasificador.js
```

## Reglas
- Ningún proyecto promete WhatsApp Business API oficial, llamadas reales ni monetización sin la cuenta del cliente.
- Los datos son ficticios (Café La Esquina); se adaptan a cada cliente.
