# Guía Cursor — 06 CRM Leads IA

## Paso 1 — Scoring
Pega en Cursor Composer:
```
En 06-crm-leads-ia, crea crm.py con puntuar(lead): +30 si presupuesto >= 5000, +25 si el mensaje contiene "mañana" o "urgente", +20 si tiene teléfono, +15 si tiene email, +10 si el canal es WhatsApp. Devuelve score 0-100 y categoría Caliente (>=70), Tibio (40-69), Frío (<40). SPAM si contiene "GANA DINERO". Guarda en datos/crm.csv. Sin clave de API.
```

## Paso 2 — Tests
```
Agrega test_crm.py con los 3 casos del README y haz que pasen.
```

## Paso 3 — CRM real (opcional)
```
Conecta HubSpot/Sheets con credenciales del cliente y sincroniza el score. Muestra un tablero simple con los leads Calientes primero.
```
