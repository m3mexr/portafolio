"""RAG por reglas: retrieval por palabras clave, sin clave de API."""
import os, sys, re
DOCS = os.path.join(os.path.dirname(__file__), "docs")
STOP = set("el la los las de en y a un una que es se su sus con por para como".split())
def fragmentos():
    out=[]
    for fn in sorted(os.listdir(DOCS)):
        if fn.endswith(".txt"):
            txt=open(os.path.join(DOCS,fn),encoding="utf-8").read()
            for line in txt.splitlines():
                if line.strip(): out.append((fn, line.strip()))
    return out
def responder(pregunta):
    palabras=set(re.findall(r"[a-záéíóúñ]+", pregunta.lower()))-STOP
    mejor, puntaje = None, 0
    for fn, frag in fragmentos():
        p=len(palabras & set(re.findall(r"[a-záéíóúñ]+", frag.lower())))
        if p>puntaje: mejor, puntaje = (fn, frag), p
    if not mejor or puntaje==0:
        return "No tengo ese dato en la base de conocimiento, te paso con el equipo."
    return f"{mejor[1]} [Fuente: {mejor[0]}]"
if __name__=="__main__":
    print(responder(" ".join(sys.argv[1:]) or "¿Cuál es la política de devoluciones?"))
