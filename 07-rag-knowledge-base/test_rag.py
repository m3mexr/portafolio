import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from rag import responder
def main():
    r=responder("¿Cuál es la política de devoluciones?"); assert "30 días" in r and "politicas.txt" in r, r; print("OK devoluciones:", r)
    r=responder("¿A qué hora abren el sábado?"); assert "14:00" in r, r; print("OK horarios:", r)
    r=responder("¿Cuánto cuesta un cohete a Marte?"); assert "No tengo ese dato" in r, r; print("OK fallback:", r)
    print("3/3 casos pasan")
if __name__=="__main__": main()
