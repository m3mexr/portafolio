import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from agente import procesar
def main():
    r,e=procesar("Quiero reservar un corte mañana a las 10"); assert e.get("accion")=="reserva_confirmada" and "10" in r, (r,e); print("OK reserva:", r)
    r,e=procesar("¿Cuánto cuesta el corte?"); assert "$150" in r, r; print("OK precio:", r)
    r,e=procesar("Quiero hablar con una persona"); assert e.get("accion")=="derivar_humano", (r,e); print("OK derivar:", r)
    print("3/3 casos pasan")
if __name__=="__main__": main()
