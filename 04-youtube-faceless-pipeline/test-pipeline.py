#!/usr/bin/env python3
"""Tests del Demo 4 — corre con: python3 test-pipeline.py (debe imprimir OK)."""
import json
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent

fallos = []


def check(nombre, cond, detalle=""):
    print(("OK  " if cond else "FALLO") + f" {nombre}" + (f" — {detalle}" if detalle and not cond else ""))
    if not cond:
        fallos.append(nombre)


guion = json.loads((BASE / "guion-escenas.json").read_text(encoding="utf-8"))
escenas = guion["escenas"]

# Caso 1: 7 escenas continuas de 0:00 a 10:00 (guion de 1629).
check("7 escenas", len(escenas) == 7, f"hay {len(escenas)}")
check("empieza en 0", escenas[0]["inicio_s"] == 0)
check("termina en 600 s (10:00)", escenas[-1]["fin_s"] == 600,
      f"termina en {escenas[-1]['fin_s']} s")
continuas = all(escenas[i]["fin_s"] == escenas[i + 1]["inicio_s"]
                for i in range(len(escenas) - 1))
check("escenas continuas sin huecos", continuas)

# Caso 2: subtítulos de una línea, máx. 42 caracteres (regla del video de Arturo).
sys.path.insert(0, str(BASE))
from pipeline import dividir_lineas, repartir_tiempos  # noqa: E402
lineas = [l for e in escenas for l in dividir_lineas(e["texto"])]
check("ninguna línea pasa de 42 caracteres",
      all(len(l) <= 42 for l in lineas),
      "línea larga: " + next((l for l in lineas if len(l) > 42), ""))
check("cada cue es una sola línea",
      all(len(repartir_tiempos(e)) == len(dividir_lineas(e["texto"]))
          for e in escenas))
check("al menos 40 líneas de subtítulo en total", len(lineas) >= 40,
      f"hay {len(lineas)}")

# Caso 3: pipeline.py --check pasa y genera SRT + lista de tomas.
r = subprocess.run([sys.executable, str(BASE / "pipeline.py"), "--check"],
                   capture_output=True, text=True)
check("pipeline.py --check pasa", r.returncode == 0, r.stdout + r.stderr)
r = subprocess.run([sys.executable, str(BASE / "pipeline.py")],
                   capture_output=True, text=True)
check("pipeline.py genera salidas", r.returncode == 0, r.stdout + r.stderr)
srt = (BASE / "salida" / "subtitulos.srt").read_text(encoding="utf-8")
check("SRT cubre 00:00:00 a 00:10:00",
      srt.startswith("1\n00:00:00,000 --> ") and "00:10:00,000" in srt)
tomas = (BASE / "salida" / "lista-tomas.csv").read_text(encoding="utf-8")
check("lista de tomas tiene 7 escenas + encabezado",
      len(tomas.strip().splitlines()) == 8)

print()
if fallos:
    print(f"FALLARON {len(fallos)} PRUEBAS: {fallos}")
    sys.exit(1)
print("Todos los casos pasan.")
