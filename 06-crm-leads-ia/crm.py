"""Lead scoring por reglas + CRM en CSV, sin clave de API."""
import csv, sys, os

def puntuar(lead):
    texto = (lead.get("mensaje","") + " " + lead.get("servicio","")).upper()
    if "GANA DINERO" in texto or "CLICK AQUÍ" in texto:
        return 0, "SPAM"
    score = 0
    try:
        if float(lead.get("presupuesto") or 0) >= 5000: score += 30
    except ValueError: pass
    if any(k in texto for k in ("MAÑANA","URGENTE","HOY")): score += 25
    if lead.get("telefono"): score += 20
    if lead.get("email"): score += 15
    if lead.get("canal","").lower() == "whatsapp": score += 10
    cat = "Caliente" if score >= 70 else "Tibio" if score >= 40 else "Frío"
    return min(score,100), cat

def procesar(path):
    out=[]
    with open(path, newline="", encoding="utf-8") as f:
        for lead in csv.DictReader(f):
            score, cat = puntuar(lead)
            out.append({**lead, "score": score, "categoria": cat})
            print(f"{score:3} {cat:9} | {lead.get('nombre')} | {lead.get('servicio')}")
    return out

if __name__ == "__main__":
    procesar(sys.argv[1] if len(sys.argv)>1 else "datos/leads.csv")
