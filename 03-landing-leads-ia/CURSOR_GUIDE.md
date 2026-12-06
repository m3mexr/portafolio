# Demo 3 — Landing inteligente + clasificador de leads con Cursor (preparado 4-dic-2026)

Objetivo del portafolio: demostrar la landing para negocio local que más se repite en
Workana (1 página, 48 h, botón de WhatsApp) con un extra que pocos ofrecen: formulario
que clasifica cada mensaje en URGENTE / NORMAL / SPAM y lo deja organizado en una hoja.
Corre sin clave de API (clasificación por reglas) y se despliega gratis.

Negocio ficticio (mismo que Demo 1 y 2): **Café La Esquina** (menú, horarios y FAQ en
`../demo1-chatbot-rag/datos/cafe.txt`).

## Qué ya está listo en esta carpeta
- `index.html` — landing funcional (hero, menú, horarios, formulario). Ábrelo en el navegador y ya clasifica.
- `clasificador.js` — reglas URGENTE/NORMAL/SPAM, usable en navegador y en Node.
- `ejemplos-prueba.json` — 3 casos validados: reservación 12 personas → URGENTE; pan dulce → NORMAL; "GANA DINERO FÁCIL CLICK AQUÍ" → SPAM.
- `test-clasificador.js` — corre con `node test-clasificador.js` (debe imprimir "Todos los casos pasan.").
- `datos/leads.csv` — encabezados para simular Google Sheets.

## Ruta rápida con Cursor (copia y pega cada prompt en orden)

### Paso 1 — Mejorar la landing en Cursor
```
Abre demo3-landing-leads/index.html y mejora el diseño: hero con foto de café,
sección de menú con precios, horarios, botón de WhatsApp flotante y formulario
(nombre, teléfono, tipo: reservación/pedido/evento/pregunta, mensaje).
Mantén clasificador.js sin cambios y que el formulario siga mostrando la
clasificación URGENTE/NORMAL/SPAM al enviar. Sin dependencias externas.
```

### Paso 2 — Conectar a Google Sheets (opcional, para el video)
```
Agrega a demo3-landing-leads una función guardarLead(lead) que, si existe la
variable SHEETS_WEBHOOK_URL, haga POST con fetch al webhook de Google Sheets
(Apps Script) con fecha, nombre, teléfono, tipo, mensaje y clasificación.
Si no hay URL configurada, que guarde en localStorage y lo diga en pantalla.
Documenta en README cómo crear el Apps Script en 5 pasos.
```

### Paso 3 — Desplegar gratis
Opción A (Vercel/Netlify): sube la carpeta a GitHub y conecta el repo; sin build.
Opción B (sin GitHub): arrastra la carpeta en Netlify Drop.
Nota para el video: di "datos ficticios, clasificación por reglas; con API de IA se adapta al negocio".

### Paso 4 — Video de 1 minuto (guion listo)
- 0:00–0:15 Recorrido rápido de la página (hero, menú, horarios).
- 0:15–0:30 Envías el formulario: "Quiero reservar para 12 personas el sábado".
- 0:30–0:45 En la hoja/leads aparece clasificado URGENTE.
- 0:45–1:00 Cierre: "Tu página convierte visitas en clientes y los organiza solo."

Voz: "Esta es una página web simple para un negocio local, pero con cerebro. El cliente
llena un formulario de reservación o pedido. La información llega directo a una hoja de
cálculo y la inteligencia artificial la clasifica sola: si es una reservación grande, la
marca urgente; si es una pregunta simple, normal; si es spam, lo descarta. Así no pierdes
ningún cliente por no contestar a tiempo y no tienes que revisar correos uno por uno. La
adapto a tu negocio con tu menú, tus fotos y tus colores. Escríbeme."

## Qué NO prometer en el portafolio
- No prometas WhatsApp Business API oficial si no la tienes: botón de WhatsApp con enlace wa.me es suficiente y dilo.
- No subas claves de API a GitHub. La clasificación por reglas no necesita ninguna.
- Precio de referencia para clientes: $2,000–$3,500 MXN, 50% anticipo, precio cerrado por escrito. La clasificación IA es upsell opcional.

## Estado
- [x] Landing + clasificador funcionando local (sin API)
- [x] 3 casos de prueba validados (`node test-clasificador.js`)
- [ ] Mejorar diseño en Cursor (Paso 1)
- [ ] Conectar Google Sheets / Apps Script (Paso 2, opcional)
- [ ] Desplegar en Vercel/Netlify y guardar URL pública
- [ ] Grabar video de 1 minuto
- [ ] Pegar link en vivo + repo en Workana/Fiverr (y adjuntar a las propuestas de landing)
