# Guía Cursor — 08 Agente de Voz

## Paso 1 — Flujo por estados
Pega en Cursor Composer:
```
En 08-ai-voice-agent, crea agente.py con una máquina de estados: saludo -> preguntar servicio -> preguntar fecha -> preguntar hora -> confirmar -> fin. Si el usuario dice "hablar con una persona" o "reclamo", deriva a humano. Sin llamadas reales ni clave de API: la entrada y salida son texto (simula STT/TTS).
```

## Paso 2 — Tests
```
Agrega test_agente.py con los 3 casos del README y haz que pasen.
```

## Paso 3 — Voz real (opcional)
```
Conecta Twilio para llamadas y ElevenLabs para TTS con credenciales del cliente. Graba cada llamada y guarda la cita en Sheets.
```
