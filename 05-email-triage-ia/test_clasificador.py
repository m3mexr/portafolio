import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from clasificador import clasificar, redactar_borrador, EJEMPLOS

def main():
    ok = 0
    for e in EJEMPLOS:
        got = clasificar(e["asunto"], e["cuerpo"])
        assert got == e["esperado"], f"{e} -> {got}"
        if got != "SPAM":
            assert redactar_borrador(got), "borrador vacío para no-spam"
        else:
            assert redactar_borrador(got) == "", "spam no debe tener borrador"
        ok += 1
        print(f"OK {got}: {e['asunto']}")
    print(f"{ok}/{len(EJEMPLOS)} casos pasan")
if __name__ == "__main__":
    main()
