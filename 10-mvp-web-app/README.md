# 10 — MVP web app (dashboard SaaS simple)

## Problema
Un cliente quiere validar una idea (SaaS interno, tablero de clientes/pedidos) sin pagar meses de desarrollo.

## Qué hace esta demo
Tablero en HTML/JS que guarda clientes y pedidos en localStorage, con búsqueda, totales y export a CSV. Sin backend ni clave de API: ideal para validar con usuarios reales en días.

## Stack
HTML + CSS + JS (sin framework), localStorage. En producción: Next.js + Supabase/Vercel.

## Cómo correr la demo
```bash
cd 10-mvp-web-app
node test-logic.js
# Abre index.html en el navegador
```

## Casos de prueba
- Agregar pedido suma al total del cliente.
- Buscar por nombre filtra la lista.
- Export CSV tiene encabezados nombre,total.

## Precio de referencia
$8,000–$20,000 MXN por MVP (según alcance). Precio cerrado, 50% de anticipo.

## Qué NO prometer
- No prometer escalabilidad ni multiusuario sin backend real.
- No prometer seguridad de datos con solo localStorage.
- No prometer que es "la app final": es un MVP para validar.
