# Guía Cursor — 05 Email Triage

## Paso 1 — Clasificador
Pega en Cursor Composer:
```
En 05-email-triage-ia, crea clasificador.py con una función clasificar(asunto, cuerpo) que devuelva URGENTE, NORMAL o SPAM por reglas: SPAM si contiene "GANA DINERO", "CLICK AQUÍ" o "cripto"; URGENTE si contiene "reservar", "urgente", "mañana" o "reclamo"; NORMAL en otro caso. Agrega redactar_borrador(clasificacion, nombre) que devuelva un borrador en español. Sin dependencias externas ni clave de API.
```

## Paso 2 — Tests
```
Agrega test_clasificador.py con pytest/unittest para los 3 casos del README y haz que pasen. Si un test falla, corrige la lógica, no el test.
```

## Paso 3 — Conexión real (opcional, Paso 2)
```
Agrega un conector Gmail/Outlook con OAuth del cliente que lea solo la bandeja, clasifique y guarde el borrador sin enviarlo. Nunca envíes correos sin aprobación explícita del cliente.
```

## Paso 4 — Video de 1 minuto
0:00-0:15 bandeja con 3 correos sin leer. 0:15-0:40 se clasifican solos. 0:40-1:00 borrador listo para revisar y enviar.
