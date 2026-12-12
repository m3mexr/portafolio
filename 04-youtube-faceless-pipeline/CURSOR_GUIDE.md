# Demo 4 — Pipeline Faceless YouTube con IA (preparado 5-dic-2026)

Objetivo del portafolio: demostrar el servicio con más crecimiento en Fiverr
2026 (**automatización de YouTube faceless +239%**, según el mapa de demanda
revisado el 4-dic-2026) con un ejemplo real y completo: el primer video de tu
propio canal de historia y curiosidades, **"La ciudad que estuvo 5 AÑOS bajo
el agua" (inundación de la Ciudad de México, 1629)**. Corre sin clave de API
en la primera versión y se puede grabar en video.

Negocio ficticio / ejemplo real: tu canal (nombre pendiente entre
**El Archivo Sumergido** y **México Misterioso**). El guion ya existe en
`~/workspace/research_notes/canal-youtube-historia-20261119/kit-inicial.md`
(~1.400–1.500 palabras, 10–11 min, con descripción, capítulos y 3 Shorts).

## Qué ya está listo en esta carpeta
- `guion-escenas.json` — guion de 1629 dividido en 7 escenas con tiempos
  (0:00–10:00), texto de narración, imagen sugerida por escena y las reglas
  de subtítulos que ya validaste.
- `pipeline.py` — sin clave de API: valida las escenas, genera
  `salida/subtitulos.srt` y `salida/lista-tomas.csv`; con `--demo` arma un
  video de prueba de 14 s con ffmpeg y subtítulos quemados.
- `test-pipeline.py` — corre con `python3 test-pipeline.py` (debe imprimir
  "Todos los casos pasan.").
- `ejemplos-prueba.json` — los 4 casos validados.

## La regla de subtítulos (ya la probaste tú)
Viene del video de Arturo (2–3 dic 2026, 36 fotos, canción "Arturo, luz de
mi andar"): **subtítulos una línea a la vez, abajo, sin tapar fotos ni
rostros; título al inicio; fotos desde que empieza la letra.** Si algo se
desfasa, se vuelve a la versión confirmada correcta y solo se cambia lo
pedido. El pipeline la aplica así: máx. 42 caracteres por línea, un solo
renglón por cue, repartido uniformemente en cada escena. Es tu estándar de
calidad y es lo que vendes en el demo: no es solo "video con IA", es video
con subtítulos que sí se leen.

## Ruta rápida con Cursor (copia y pega cada prompt en orden)

### Paso 1 — Probar el pipeline tal cual
```bash
cd demo4-youtube-faceless
python3 test-pipeline.py
python3 pipeline.py --demo
```
Debes ver `salida/demo.mp4` de ~14 s (2 s por escena) con el título de cada
escena y subtítulos quemados. Si pasa, el pipeline funciona; lo demás es
cambiar contenido, no código.

### Paso 2 — Voz en off con IA (sin pagar al inicio)
Pega en Cursor Composer:
```
En demo4-youtube-faceless agrega un script voz.py que:
- lea guion-escenas.json y concatene el texto de las 7 escenas en narracion.txt
- si existe ELEVENLABS_API_KEY, genere el audio con ElevenLabs (voz documental en español)
- si no hay clave, use Edge TTS gratis (edge-tts, voz es-MX-DaliaNeural o es-ES-AlvaroNeural)
  y guarde salida/narracion.mp3
- imprima la duración real del audio con ffprobe para comparar con los 600 s del guion
Documenta en README cómo instalar edge-tts y cómo cambiar de voz.
```

### Paso 3 — Imágenes y video final con ffmpeg
Pega en Cursor:
```
Agrega a pipeline.py una función armar_video() que:
- lea imagenes/ (una imagen por escena, nombres escena-1.jpg ... escena-7.jpg;
  si no existen, que avise qué falta según lista-tomas.csv y no falle)
- aplique zoom suave (zoompan) a cada imagen durante su escena, con fundido
  entre escenas
- mezcle salida/narracion.mp3 con música de fondo de YouTube Audio Library
  a -20 dB
- queme salida/subtitulos.srt abajo, con margen, una línea a la vez
- exporte salida/video-final.mp4 en 1920x1080
No uses imágenes generadas que parezcan fotos reales de 1629: usa Pexels/Pixabay
y dominio público (mapas antiguos, grabados coloniales, Centro Histórico actual).
```

### Paso 4 — Miniatura + Shorts (el upsell)
Pega en Cursor:
```
Genera en demo4-youtube-faceless:
- miniatura.txt con el texto "5 AÑOS BAJO EL AGUA" y la descripción de la
  imagen (mapa antiguo de Tenochtitlan + rostro sorprendido, fondo oscuro)
- 3 guiones cortos en shorts.md a partir del guion: (1) el ingeniero que
  bloqueó el canal, 60 s; (2) ¿cuánto tiempo estuvo México bajo el agua?, 45 s;
  (3) la ciudad que casi abandonan, 60 s. Cada uno con gancho en los primeros
  3 segundos y cierre con suscripción.
```

### Paso 5 — Video de 1 minuto para el portafolio (guion listo)
- 0:00–0:15 Muestras el guion en 7 escenas y la lista de tomas generada.
- 0:15–0:35 Corres `pipeline.py --demo`: se ven subtítulos de una línea, abajo.
- 0:35–0:50 Muestras el video final de 1629 (o el demo) y la miniatura.
- 0:50–1:00 Cierre: "De guion a video con subtítulos, miniatura y Shorts, sin
  grabarte. Te armo tu canal faceless con tu tema."

Voz: "Este es un canal de YouTube sin salir en cámara. Yo te entrego el guion
con fuentes, la voz en off, las imágenes de archivo, los subtítulos sincronizados
línea por línea y la miniatura. Tú solo apruebas el tema. Así se ve el proceso
completo, de guion a video publicado, y lo puedo repetir cada semana con tu
tema."

## Qué NO prometer en el portafolio
- No prometas monetización ni vistas: el canal es un experimento y las cifras
  de 1629 son estimaciones de las crónicas (di "las crónicas hablan de").
- No uses imágenes que parezcan fotos reales de 1629 ni afirmes como dato único
  lo que varía entre fuentes (36 vs 40 horas de lluvia; víctimas estimadas).
- No subas claves de API a GitHub. La versión por reglas no necesita ninguna.
- Precio de referencia para clientes: **setup del pipeline $4,000–$8,000 MXN**
  (guion + voz + video + miniatura + Shorts) o **$800–$1,500 MXN por video**
  suelto, 50% anticipo, precio cerrado por escrito. Es referencia de portafolio,
  no tarifa verificada en plataforma.

## Orden sugerido (ruta de 4 semanas, del mapa del 4-dic)
Semana 1: desplegar Demo 1 (Streamlit) y grabar su video.
Semana 2: Demo 2 n8n en Cursor. Semana 3: Demo 3 landing en Vercel.
**Semana 4: este Demo 4** — y de paso publicas el primer video de tu canal
con el mismo pipeline. Un solo trabajo, dos resultados: portafolio + canal.
