# 09 — Migración Zapier/Make → n8n

## Problema
Un negocio paga $400–$600 USD/mes en Zapier/Make por flujos que n8n puede correr por mucho menos (autoalojado).

## Qué hace esta demo
Checklist de migración + workflow n8n de ejemplo (Webhook → Code → Sheets → Email) + calculadora de ahorro. El cliente ya tiene los flujos y quiere dejar de pagar la suscripción cara.

## Stack
n8n (Docker o n8n.cloud), JSON, Python para la calculadora.

## Cómo correr la demo
```bash
cd 09-migracion-zapier-n8n
python3 test_ahorro.py
python3 calcular_ahorro.py 500 20
# Importa workflow-migrado.json en n8n
```

## Casos de prueba
- Zapier $500/mes, 15 zaps → ahorro anual > $5,000 USD vs n8n $20/mes.
- Checklist cubre: inventario de zaps, credenciales, pruebas, rollback.

## Precio de referencia
$500–$2,000 USD por migración (según número de zaps, típico 15 zaps en una semana). Precio cerrado, 50% de anticipo.

## Qué NO prometer
- No prometer que todos los zaps se migran 1:1 sin cambios.
- No prometer cero downtime sin ventana de pruebas.
- No prometer el costo de hosting de n8n sin cotizarlo.
