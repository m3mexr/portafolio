# 05 — Clasificación de correo con IA (Email Triage)

## Problema
Un negocio pequeño recibe 100+ correos al día y pierde ventas porque los urgentes se entierran entre spam y newsletters.

## Qué hace esta demo
Clasifica cada correo en **URGENTE / NORMAL / SPAM** por reglas (sin clave de API) y redacta un borrador de respuesta. La versión con API usa el mismo formato de salida, solo cambia el clasificador.

## Stack
Python 3.10+ (solo librería estándar), CSV/JSON.

## Cómo correr la demo
```bash
cd 05-email-triage-ia
python3 test_clasificador.py
python3 clasificador.py --ejemplo
```

## Casos de prueba
- "Quiero reservar para 12 personas mañana" → URGENTE + borrador de confirmación.
- "¿Tienen pan dulce hoy?" → NORMAL.
- "GANA DINERO FÁCIL CLICK AQUÍ" → SPAM, sin borrador.

## Precio de referencia
$3,000–$6,000 MXN por setup + $500–$1,000 MXN/mes de mantenimiento. Precio cerrado, 50% de anticipo.

## Qué NO prometer
- No prometer que responda solo sin revisión humana: siempre hay revisión antes de enviar.
- No prometer acceso a Gmail/Outlook sin credenciales del cliente.
- No prometer 100% de precisión en spam.
