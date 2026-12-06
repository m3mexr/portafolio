"""Clasificación de correos por reglas, sin clave de API."""
import argparse, json

SPAM = ["GANA DINERO", "CLICK AQUÍ", "CLICK AQUI", "CRIPTO", "HERENCIA"]
URGENTE = ["RESERVAR", "RESERVA", "URGENTE", "MAÑANA", "RECLAMO", "CANCELAR"]

def clasificar(asunto, cuerpo):
    texto = f"{asunto} {cuerpo}".upper()
    if any(k in texto for k in SPAM):
        return "SPAM"
    if any(k in texto for k in URGENTE):
        return "URGENTE"
    return "NORMAL"

def redactar_borrador(clasificacion, nombre="Cliente"):
    if clasificacion == "SPAM":
        return ""
    if clasificacion == "URGENTE":
        return f"Hola {nombre}, gracias por escribirnos. Atendemos tu solicitud con prioridad y te confirmamos en breve. ¿Nos confirmas fecha y número de personas?"
    return f"Hola {nombre}, gracias por tu mensaje. Con gusto te ayudamos, te respondemos hoy mismo en horario de atención."

EJEMPLOS = [
    {"asunto": "Reservar mesa", "cuerpo": "Quiero reservar para 12 personas mañana", "esperado": "URGENTE"},
    {"asunto": "Pan dulce", "cuerpo": "¿Tienen pan dulce hoy?", "esperado": "NORMAL"},
    {"asunto": "Oferta", "cuerpo": "GANA DINERO FÁCIL CLICK AQUÍ", "esperado": "SPAM"},
]

if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--ejemplo", action="store_true"); a = p.parse_args()
    for e in EJEMPLOS:
        c = clasificar(e["asunto"], e["cuerpo"])
        print(f"{c:8} | {e['asunto']} -> {redactar_borrador(c)[:80]}")
