"""Ahorro al migrar de Zapier/Make a n8n."""
import sys
def ahorro(zapier_mes, n8n_mes=20):
    mensual = zapier_mes - n8n_mes
    return {"ahorro_mensual_usd": mensual, "ahorro_anual_usd": mensual*12}
if __name__=="__main__":
    z=float(sys.argv[1]) if len(sys.argv)>1 else 500
    n=float(sys.argv[2]) if len(sys.argv)>2 else 20
    r=ahorro(z,n)
    print(f"Zapier ${z}/mes vs n8n ${n}/mes -> ahorro ${r['ahorro_mensual_usd']}/mes, ${r['ahorro_anual_usd']}/año")
