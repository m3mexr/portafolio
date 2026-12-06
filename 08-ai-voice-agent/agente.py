"""Agente de voz simulado (texto), flujo de reserva por estados."""
import re
PRECIOS={"corte":150,"barba":120,"tinte":300}
def procesar(mensaje, estado=None):
    estado=estado or {}
    t=mensaje.lower()
    if any(k in t for k in ("persona","humano","operador","reclamo")):
        return "Te paso con una persona del equipo, un momento por favor.", {**estado,"accion":"derivar_humano"}
    if "reservar" in t or "cita" in t or "mañana" in t:
        hora=re.search(r"(\d{1,2})(?::(\d{2}))?\s*(am|pm)?", t)
        estado={**estado,"accion":"reserva_confirmada","fecha":"mañana","hora":hora.group(0) if hora else "10:00"}
        return f"Perfecto, te reservo para mañana a las {estado['hora']}. ¿Confirmas?", estado
    for serv, precio in PRECIOS.items():
        if serv in t:
            return f"El {serv} cuesta ${precio} MXN. ¿Quieres reservar?", {**estado,"accion":"informar_precio","servicio":serv}
    return "Hola, soy el asistente. ¿Quieres reservar una cita o saber un precio?", estado
if __name__=="__main__":
    for m in ["Quiero reservar un corte mañana a las 10","¿Cuánto cuesta el corte?","Quiero hablar con una persona"]:
        r,_=procesar(m)
        print("> " + m)
        print("  " + r)
