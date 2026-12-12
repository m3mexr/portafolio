#!/usr/bin/env python3
"""Demo 4 — Pipeline faceless YouTube con IA (sin clave de API).

Entrada : guion-escenas.json (7 escenas del video de 1629, con tiempos).
Salida  : salida/subtitulos.srt  (una línea a la vez, abajo, máx. 42 caracteres)
          salida/lista-tomas.csv (plan de imágenes por escena)
          salida/demo.mp4        (solo con --demo: video de prueba de 14 s,
                                  2 s por escena, con subtítulos quemados)

Reglas de subtítulos: las que Lupo ya validó en el video de Arturo
(3-dic-2026): una línea a la vez, abajo, sin tapar fotos ni rostros.
Si una línea se desfasa, se corrige el tiempo, no se cambia el texto.

Uso:
    python3 pipeline.py            # genera SRT + lista de tomas
    python3 pipeline.py --demo     # además arma el video de prueba con ffmpeg
    python3 pipeline.py --check    # solo valida escenas y subtítulos (para tests)
"""
import csv
import json
import subprocess
import sys
import textwrap
from pathlib import Path

BASE = Path(__file__).resolve().parent
SALIDA = BASE / "salida"
MAX_CHARS = 42
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def cargar_guion():
    with open(BASE / "guion-escenas.json", encoding="utf-8") as f:
        return json.load(f)


def validar(guion):
    escenas = guion["escenas"]
    errores = []
    if len(escenas) != 7:
        errores.append(f"Se esperaban 7 escenas, hay {len(escenas)}")
    esperado = 0
    for e in escenas:
        if e["inicio_s"] != esperado:
            errores.append(
                f"Escena {e['id']}: empieza en {e['inicio_s']}s, se esperaba {esperado}s"
            )
        if e["fin_s"] <= e["inicio_s"]:
            errores.append(f"Escena {e['id']}: fin <= inicio")
        esperado = e["fin_s"]
    if esperado != guion["duracion_total_s"]:
        errores.append(
            f"Duración total {esperado}s != {guion['duracion_total_s']}s declarados"
        )
    return errores


def dividir_lineas(texto):
    """Divide el texto en líneas de máx. 42 caracteres, sin cortar palabras."""
    return textwrap.wrap(texto, width=MAX_CHARS, break_long_words=False,
                         break_on_hyphens=False)


def repartir_tiempos(escena):
    """Reparte las líneas de una escena uniformemente en su duración."""
    lineas = dividir_lineas(escena["texto"])
    dur = escena["fin_s"] - escena["inicio_s"]
    cues = []
    for i, linea in enumerate(lineas):
        inicio = escena["inicio_s"] + dur * i / len(lineas)
        fin = escena["inicio_s"] + dur * (i + 1) / len(lineas)
        cues.append((inicio, fin, linea))
    return cues


def fmt_srt(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def generar_srt(guion, ruta):
    cues = []
    for escena in guion["escenas"]:
        cues.extend(repartir_tiempos(escena))
    with open(ruta, "w", encoding="utf-8") as f:
        for i, (ini, fin, linea) in enumerate(cues, 1):
            f.write(f"{i}\n{fmt_srt(ini)} --> {fmt_srt(fin)}\n{linea}\n\n")
    return len(cues)


def generar_tomas(guion, ruta):
    with open(ruta, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["escena", "titulo", "inicio_s", "fin_s", "duracion_s",
                    "lineas_subtitulo", "imagen_sugerida"])
        for e in guion["escenas"]:
            w.writerow([e["id"], e["titulo"], e["inicio_s"], e["fin_s"],
                        e["fin_s"] - e["inicio_s"],
                        len(dividir_lineas(e["texto"])), e["imagen_sugerida"]])


def construir_demo(guion):
    """Arma un video de prueba de 14 s (2 s por escena) con ffmpeg."""
    SALIDA.mkdir(exist_ok=True)
    colores = ["0x1a2a4a", "0x2a4a1a", "0x4a2a1a", "0x1a4a4a",
               "0x3a1a4a", "0x4a4a1a", "0x222222"]
    # 1) Un clip de color por escena, con el título quemado abajo.
    clips = []
    for e, color in zip(guion["escenas"], colores):
        clip = SALIDA / f"clip_escena_{e['id']}.mp4"
        titulo = e["titulo"].replace("'", "").replace(":", " -")
        subprocess.run([
            "ffmpeg", "-y", "-v", "error",
            "-f", "lavfi", "-i", f"color=c={color}:s=1280x720:d=2:r=30",
            "-vf", f"drawtext=fontfile={FONT}:text='{titulo}':"
                   "fontsize=36:fontcolor=white:x=(w-text_w)/2:y=h-90:"
                   "box=1:boxcolor=black@0.6:boxborderw=12",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", str(clip),
        ], check=True)
        clips.append(clip)
    # 2) SRT de prueba con los tiempos escalados a 14 s.
    escala = 14 / guion["duracion_total_s"]
    demo_srt = SALIDA / "demo.srt"
    cues = []
    for escena in guion["escenas"]:
        for ini, fin, linea in repartir_tiempos(escena):
            cues.append((ini * escala, fin * escala, linea))
    with open(demo_srt, "w", encoding="utf-8") as f:
        for i, (ini, fin, linea) in enumerate(cues, 1):
            f.write(f"{i}\n{fmt_srt(ini)} --> {fmt_srt(fin)}\n{linea}\n\n")
    # 3) Concatenar y quemar subtítulos.
    lista = SALIDA / "concat.txt"
    lista.write_text("".join(f"file '{c.name}'\n" for c in clips),
                     encoding="utf-8")
    video = SALIDA / "demo.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
        "-i", str(lista), "-vf", f"subtitles={demo_srt}",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", str(video),
    ], check=True)
    for c in clips:
        c.unlink()
    lista.unlink()
    return video, len(cues)


def duracion_video(ruta):
    out = subprocess.run([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "csv=p=0", str(ruta),
    ], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def main():
    solo_check = "--check" in sys.argv
    con_demo = "--demo" in sys.argv
    guion = cargar_guion()
    errores = validar(guion)
    if errores:
        print("ERRORES DE VALIDACIÓN:")
        for e in errores:
            print(" -", e)
        sys.exit(1)
    # Validar subtítulos: ninguna línea pasa de 42 caracteres.
    total_lineas = sum(len(dividir_lineas(e["texto"]))
                       for e in guion["escenas"])
    for e in guion["escenas"]:
        for linea in dividir_lineas(e["texto"]):
            assert len(linea) <= MAX_CHARS, linea
    print(f"OK: 7 escenas continuas, 0:00-10:00 ({guion['duracion_total_s']} s)")
    print(f"OK: {total_lineas} líneas de subtítulo, máx. {MAX_CHARS} caracteres, "
          "una línea a la vez")
    if solo_check:
        return
    SALIDA.mkdir(exist_ok=True)
    n = generar_srt(guion, SALIDA / "subtitulos.srt")
    generar_tomas(guion, SALIDA / "lista-tomas.csv")
    print(f"OK: salida/subtitulos.srt con {n} cues")
    print("OK: salida/lista-tomas.csv con el plan de imágenes por escena")
    if con_demo:
        video, n_demo = construir_demo(guion)
        d = duracion_video(video)
        print(f"OK: salida/demo.mp4 de {d:.1f} s con {n_demo} cues quemados")
        assert 13.5 <= d <= 14.5, f"duración inesperada: {d}"


if __name__ == "__main__":
    main()
