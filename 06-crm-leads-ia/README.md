# 06 — CRM de leads con IA (lead scoring)

## Problema
Los leads llegan por WhatsApp, formulario y correo y nadie sabe cuál atender primero; los buenos se enfrían.

## Qué hace esta demo
Puntúa cada lead de 0 a 100 por reglas (presupuesto, urgencia, canal, datos completos), lo clasifica en **Caliente / Tibio / Frío** y lo guarda en un CRM en CSV. El enriquecimiento es simulado (mock) en esta versión.

## Stack
Python 3.10+ (solo librería estándar), CSV.

## Cómo correr la demo
```bash
cd 06-crm-leads-ia
python3 test_crm.py
python3 crm.py datos/leads.csv
```

## Casos de prueba
- Lead con presupuesto alto + "mañana" + teléfono → Caliente (≥70).
- Lead sin presupuesto ni teléfono → Frío (<40).
- Lead con "GANA DINERO" → SPAM, no entra al CRM.

## Precio de referencia
$4,000–$7,000 MXN setup + $800–$1,500 MXN/mes. Precio cerrado, 50% de anticipo.

## Qué NO prometer
- No prometer datos reales de enriquecimiento sin una fuente pagada (Clearbit, etc.).
- No prometer integración con HubSpot/Salesforce sin credenciales del cliente.
- No prometer que el score predice ventas con certeza: es una prioridad, no una garantía.
