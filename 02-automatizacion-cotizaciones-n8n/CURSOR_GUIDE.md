# Demo 2 — Automatización de cotizaciones con Cursor + n8n (preparado 4-dic-2026)

Objetivo del portafolio: demostrar el proyecto que más se repite en Workana/Fiverr
(formulario → Sheets → IA redacta → PDF → confirmación) sin necesitar cuentas de pago
ni claves de API para la primera versión. Todo corre local y se puede grabar en video.

Negocio ficticio (mismo que Demo 1): **Café La Esquina**.
Precios de ejemplo (tabla en Sheets/CSV):
- Diseño de menú: $1,500 MXN
- Página web: $4,500 MXN
- Chatbot: $6,000 MXN
Descuento 10% si cantidad >= 3. Anticipo sugerido 50%. Entrega: 5 días hábiles.

## Ruta rápida con Cursor (copia y pega cada prompt en orden)

### Paso 1 — Crear la estructura
Pega en Cursor Composer:
```
Crea una carpeta demo2-n8n-cotizaciones con:
- README.md
- datos/precios.csv con columnas: servicio,precio
- datos/cotizaciones.csv (vacío con encabezados)
- src/calcular.py con una función calcular_cotizacion(nombre, servicio, cantidad, fecha_deseada)
  que lea precios.csv, aplique 10% de descuento si cantidad>=3, calcule subtotal, descuento,
  total, anticipo 50% y clasifique el lead: URGENTE si cantidad>=3 o si la fecha deseada es
  en 7 días o menos, NORMAL en otro caso, SPAM si el mensaje contiene "GANA DINERO" o "CLICK AQUÍ".
  Si no hay clave de API, la clasificación debe ser por reglas (sin IA externa).
- src/generar_pdf.py que reciba el resultado y genere un PDF simple con nombre, servicio,
  cantidad, subtotal, descuento, total, anticipo y fecha de entrega (usa fpdf2 o reportlab).
- src/app.py con FastAPI: POST /cotizar recibe JSON {nombre, telefono, servicio, cantidad, fecha_deseada}
  y devuelve {cotizacion, clasificacion, pdf_path}. GET /health responde ok.
- tests/test_cotizacion.py con los 3 casos de abajo.
Usa solo dependencias ligeras y documenta cómo correrlo en README.
```

### Paso 2 — Casos de prueba (deben pasar antes de grabar)
1. María González, chatbot, cantidad 1, fecha 15 dic → total $6,000, anticipo $3,000, entrega 5 días hábiles.
2. Juan Pérez, diseño de menú, cantidad 3 → subtotal $4,500, descuento 10% = $450, total $4,050, clasificación URGENTE.
3. Mensaje con "GANA DINERO FÁCIL CLICK AQUÍ" → clasificación SPAM y no se genera cotización válida.

Pega en Cursor:
```
Agrega tests con pytest para los 3 casos anteriores y haz que pasen.
Si un test falla, corrige la lógica, no el test.
```

### Paso 3 — n8n (flujo para el video)
Importa `workflow-demo2.json` en n8n (local con Docker o n8n.cloud gratis).
Nodos del flujo:
1. **Webhook** (POST /cotizar) — recibe el formulario.
2. **Code (JavaScript)** — calcula subtotal/descuento/total/anticipo con la misma tabla de precios.
   Si no quieres depender de API de IA, deja la redacción como plantilla con variables.
3. **IF** — si clasificación es SPAM, termina; si no, continúa.
4. **Google Sheets** (opcional, demo con CSV si no hay credenciales) — agrega fila a la hoja.
5. **HTTP Request / Code** — genera el PDF (o usa el endpoint Python de Paso 1).
6. **Email Send / Set (simulado)** — mensaje de confirmación:
   "Recibimos tu solicitud, te enviamos tu cotización. Total: $X. Anticipo 50%: $Y."
   Nota para el video: si no hay WhatsApp Business API, simula con email y dilo.

Pega en Cursor si prefieres generar el workflow:
```
Genera un workflow de n8n en JSON con nodos: Webhook -> Code (cálculo de cotización
con tabla de precios en el código) -> IF SPAM -> Google Sheets (append) -> Set
(mensaje de confirmación con total y anticipo). Incluye datos de ejemplo en el nodo Code.
```

### Paso 4 — Formulario simple
Formulario HTML (o Google Forms) con campos: nombre, teléfono, servicio (select con las
3 opciones), cantidad, fecha deseada. Al enviar hace POST al webhook/n8n o a /cotizar.

### Paso 5 — Video de 1 minuto (guion listo)
- 0:00–0:10 Llenas el formulario (María González, chatbot, 1, 15 dic).
- 0:10–0:25 Se crea la fila en Sheets/CSV en vivo.
- 0:25–0:40 Se genera el PDF con nombre, servicio y total $6,000.
- 0:40–0:50 Llega la confirmación "Recibimos tu solicitud, te enviamos tu cotización".
- 0:50–1:00 Cierre: "Cotizar a mano te toma horas; esto lo hace solo en segundos."

Voz: "Este es un sistema que cotiza solo. El cliente llena un formulario con lo que
necesita. Automáticamente se guarda en una hoja de cálculo, la inteligencia artificial
redacta la cotización con tus precios, genera un PDF profesional y le manda confirmación
al cliente. Lo que antes te tomaba dos horas, ahora se hace en segundos, sin errores de
cálculo. Lo adapto a tu negocio: servicios, precios y formato de cotización. Escríbeme."

## Qué NO prometer en el portafolio
- No prometas WhatsApp Business API oficial si no la tienes: simula con email/Telegram y dilo.
- No subas claves de API a GitHub. Usa variables de entorno (OPENAI_API_KEY) solo si activas la versión con IA.
- Precio de referencia para clientes: $3,000–$5,000 MXN, 50% anticipo, precio cerrado por escrito.

## Estado
- [ ] Crear estructura con Paso 1
- [ ] Tests de los 3 casos en verde
- [ ] Importar workflow en n8n y probar con María González
- [ ] Generar PDF de ejemplo y guardarlo en outputs/
- [ ] Grabar video de 1 minuto
- [ ] Pegar link en vivo + repo en Workana/Fiverr

Archivos de apoyo en esta carpeta: `workflow-demo2.json`, `datos/precios.csv`, `ejemplos-prueba.json`.
