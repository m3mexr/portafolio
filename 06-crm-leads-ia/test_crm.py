import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from crm import puntuar
def main():
    s,c = puntuar({"presupuesto":"6000","mensaje":"Quiero un chatbot para mañana","telefono":"7221234567","email":"a@b.com","canal":"whatsapp"})
    assert c=="Caliente" and s>=70, (s,c); print(f"OK Caliente {s}")
    s,c = puntuar({"presupuesto":"","mensaje":"Quiero info","telefono":"","email":"","canal":"correo"})
    assert c=="Frío" and s<40, (s,c); print(f"OK Frío {s}")
    s,c = puntuar({"mensaje":"GANA DINERO FÁCIL CLICK AQUÍ"})
    assert c=="SPAM" and s==0, (s,c); print("OK SPAM")
    print("3/3 casos pasan")
if __name__=="__main__": main()
