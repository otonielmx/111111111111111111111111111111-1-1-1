#!/usr/bin/env python3
"""Lee expedientes_ejidos/*/FICHA.md y regenera expedientes_ejidos/RESUMEN.md.

Uso, desde la raíz del repositorio: python3 -I expedientes_ejidos/contar.py
"""
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
ESTADOS = ("CONSTA", "CONSTA PARCIAL", "TESTADO", "NO LOCALIZADO")


def leer(ruta):
    texto = ruta.read_text(encoding="utf-8")
    mun = re.search(r"^- Municipio: (.+)$", texto, re.M)
    exp = re.search(r"^- Expediente: (.+)$", texto, re.M)
    if not mun or not exp:
        sys.exit(f"{ruta}: falta Municipio o Expediente")
    piezas = {}
    for linea in texto.splitlines():
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        if linea.startswith("|") and len(celdas) == 5 and celdas[0].isdigit():
            if celdas[2] not in ESTADOS:
                sys.exit(f"{ruta}: estado desconocido en la pieza {celdas[0]}: {celdas[2]}")
            piezas[int(celdas[0])] = (celdas[1], celdas[2])
    if sorted(piezas) != list(range(1, 11)):
        sys.exit(f"{ruta}: la lista de control debe tener las piezas 1 a 10")
    cuenta = {e: sum(p[1] == e for p in piezas.values()) for e in ESTADOS}
    esperada = (f"Piezas: {cuenta['CONSTA']} de 10 constan "
                f"({cuenta['CONSTA PARCIAL']} parciales, {cuenta['TESTADO']} testadas)")
    if texto.splitlines()[0] != esperada:
        print(f"AVISO {ruta}: la primera línea no coincide; debe ser: {esperada}", file=sys.stderr)
    return mun.group(1), exp.group(1), piezas, cuenta, ruta.parent.name


def orden(f):
    numero, anio = f[1].split("/")
    return f[0], int(anio), int(numero)


def main():
    fichas = sorted((leer(r) for r in BASE.glob("*/FICHA.md")), key=orden)
    if not fichas:
        sys.exit("No hay fichas")
    out = ["# Resumen de expedientes agrarios", "",
           "Generado por `python3 -I expedientes_ejidos/contar.py`; no editar a mano. "
           "Solo cuenta como constancia el estado CONSTA. Los 38 probables (`PROBABLES.md`) no se cuentan.", "",
           "| Municipio | Expediente | N de 10 | Parciales | Testadas | No localizadas (qué falta) |",
           "|---|---|---|---|---|---|"]
    for mun, exp, piezas, c, carpeta in fichas:
        falta = ", ".join(str(n) for n in sorted(piezas) if piezas[n][1] == "NO LOCALIZADO") or "-"
        out.append(f"| {mun} | [{exp}]({carpeta}/FICHA.md) | {c['CONSTA']} | {c['CONSTA PARCIAL']} "
                   f"| {c['TESTADO']} | {falta} |")
    nombres = {n: p[0] for n, p in fichas[0][2].items()}
    out += ["", "Piezas: " + "; ".join(f"{n} = {nombres[n]}" for n in sorted(nombres)) + ".",
            "", "## Totales por municipio", "",
            "| Municipio | Expedientes | Constan | Parciales | Testadas | No localizadas | Posibles |",
            "|---|---|---|---|---|---|---|"]

    def fila(nombre, grupo):
        s = [sum(f[3][e] for f in grupo) for e in ESTADOS]
        return f"| {nombre} | {len(grupo)} | {s[0]} | {s[1]} | {s[2]} | {s[3]} | {10 * len(grupo)} |"

    for mun in sorted({f[0] for f in fichas}):
        out.append(fila(mun, [f for f in fichas if f[0] == mun]))
    out.append(fila("**Total**", fichas))
    constan = sum(f[3]["CONSTA"] for f in fichas)
    total = f"**Total general: {constan} de {10 * len(fichas)} piezas** ({len(fichas)} expedientes)."
    out += ["", total, "", "## Piezas que más faltan", "",
            "Ordenadas por NO LOCALIZADO; la última columna cuenta todo lo que no es CONSTA.", "",
            "| Pieza | No localizada | Testada | Parcial | Sin CONSTA |", "|---|---|---|---|---|"]
    filas = []
    for n in sorted(nombres):
        s = {e: sum(f[2][n][1] == e for f in fichas) for e in ESTADOS}
        filas.append((-s["NO LOCALIZADO"], -(len(fichas) - s["CONSTA"]), n, s))
    for _, _, n, s in sorted(filas, key=lambda x: x[:3]):
        out.append(f"| {n}. {nombres[n]} | {s['NO LOCALIZADO']} | {s['TESTADO']} "
                   f"| {s['CONSTA PARCIAL']} | {len(fichas) - s['CONSTA']} |")
    (BASE / "RESUMEN.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(total.replace("*", ""))


if __name__ == "__main__":
    main()
