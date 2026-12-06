# 08 — Agente de voz con IA (reservas por teléfono)

## Problema
Clínicas, barberías y restaurantes pierden citas porque nadie contesta el teléfono fuera de horario.

## Qué hace esta demo
Simula un agente de voz que atiende, pregunta servicio/fecha/hora, confirma la cita y deriva a humano si detecta reserva o reclamo. STT/TTS son simulados en esta versión (texto), sin llamadas reales.

## Stack
Python 3.10+ (solo librería estándar). En producción: Twilio + ElevenLabs/OpenAI Realtime (con cuenta del cliente).

## Cómo correr la demo
```bash
cd 08-ai-voice-agent
python3 test_agente.py
python3 agente.py
```

## Casos de prueba
- "Quiero reservar un corte mañana a las 10" → cita confirmada con fecha/hora.
- "¿Cuánto cuesta el corte?" → responde precio, sin reservar.
- "Quiero hablar con una persona" → deriva a humano.

## Precio de referencia
$5,000–$10,000 MXN setup + costo de llamadas Twilio/ElevenLabs aparte. Precio cerrado, 50% de anticipo.

## Qué NO prometer
- No prometer llamadas reales sin Twilio y sin número del cliente.
- No prometer voz idéntica a una persona.
- No prometer que nunca se equivoca: siempre hay opción de hablar con humano.
