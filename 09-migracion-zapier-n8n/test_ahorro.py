import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from calcular_ahorro import ahorro
def main():
    r=ahorro(500,20); assert r["ahorro_mensual_usd"]==480 and r["ahorro_anual_usd"]==5760, r; print("OK ahorro 500->20:", r)
    r=ahorro(400,20); assert r["ahorro_anual_usd"]==4560, r; print("OK ahorro 400->20:", r)
    print("2/2 casos pasan")
if __name__=="__main__": main()
