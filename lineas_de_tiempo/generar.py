#!/usr/bin/env python3
"""Genera las tres líneas de tiempo a partir de eventos.csv (solo biblioteca estándar)."""
import csv, datetime, os, re, sys
from collections import defaultdict

D = os.path.dirname(os.path.abspath(__file__))
COLS = "id fecha_iso fecha_texto ambito estado municipio tema hecho quien cifra fuente etiqueta cotejo origen nota".split()
MESES = "ene feb mar abr may jun jul ago sep oct nov dic".split()
NOTA = """**Nota de método.** Fuente única: `eventos.csv` (cada fila conserva su origen en el repositorio). La mayoría son reportes de agente sin cotejar; la columna «Cotejo» lo indica.
La ausencia en línea no prueba que algo no ocurrió. Aparecer en un acto no es señalamiento. Nada aquí afirma corrupción ni irregularidad; lo que se atribuye es «según» la fuente.
No se estiman montos. Los eventos pueden repetirse si dos fuentes describen el mismo hecho de forma distinta. Las notas de cada fila (correcciones, contradicciones, «no atribuir a este ducto») van bajo el hecho.
"""

def celda(t):
    return " ".join((t or "").split()).replace("|", "\\|")

def clave(e):
    f = e["fecha_iso"]
    return (f + "-00-00"[len(f) - 4:] if f else "9999", e["id"])

def fecha(e):
    f = e["fecha_iso"]
    if not f:
        return e["fecha_texto"] or "sin fecha"
    p = f.split("-")
    if len(p) == 3:
        r = f"{int(p[2])}-{MESES[int(p[1]) - 1]}-{p[0]}"
    elif len(p) == 2:
        r = f"{MESES[int(p[1]) - 1]}-{p[0]}"
    else:
        r = p[0]
    t = e["fecha_texto"]
    if t and t not in (r, f):
        r += f" ({t})"
    return r

def tabla(evs):
    out = ["| Fecha | Hecho | Quién | Cifra | Fuente | Etiqueta | Cotejo |", "|---|---|---|---|---|---|---|"]
    for e in evs:
        hecho = celda(e["hecho"])
        if e["nota"]:
            hecho += f"<br>*Nota: {celda(e['nota'])}*"
        fuente = celda(e["fuente"] or e["origen"])
        if e["fuente"] and e["origen"]:
            fuente += f"<br>({celda(e['origen'])})"
        out.append("| " + " | ".join([celda(fecha(e)), hecho, celda(e["quien"]), celda(e["cifra"]), fuente,
                                      celda(e["etiqueta"]), celda(e["cotejo"])]) + " |")
    return out

def bloque(evs, nivel):
    """Con fecha, en orden; al final los de «Sin fecha precisa»."""
    evs = sorted(evs, key=clave)
    con = [e for e in evs if e["fecha_iso"]]
    sin = [e for e in evs if not e["fecha_iso"]]
    out = tabla(con) if con else []
    if sin:
        out += ["", "#" * nivel + " Sin fecha precisa", ""] + tabla(sin)
    return out + [""]

def cabecera(titulo, n, extra=""):
    return [f"# {titulo}", "", f"Generado: {datetime.date.today().isoformat()}. Eventos: {n}.{extra}", "", NOTA]

def escribe(nombre, lineas):
    with open(os.path.join(D, nombre), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lineas).rstrip() + "\n")

def lista(t):
    return [x.strip() for x in t.split(";") if x.strip()]

def main():
    with open(os.path.join(D, "eventos.csv"), encoding="utf-8-sig", newline="") as fh:
        evs = [{k: (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(fh)]
    vistos = set()
    num = max([int(m[1]) for e in evs if (m := re.fullmatch(r"E(\d+)", e.get("id", "")))] or [0])
    errores = []
    for i, e in enumerate(evs, 2):
        for c in COLS:
            e.setdefault(c, "")
        if not e["id"]:            # filas nuevas sin id: se les asigna solo en la salida
            num += 1
            e["id"] = f"E{num:04d}"
        if e["id"] in vistos:
            errores.append(f"fila {i}: id repetido {e['id']}")
        vistos.add(e["id"])
        if e["fecha_iso"]:
            try:
                if not re.fullmatch(r"\d{4}(-\d\d(-\d\d)?)?", e["fecha_iso"]):
                    raise ValueError
                datetime.date(*([int(x) for x in e["fecha_iso"].split("-")] + [1, 1])[:3])
            except ValueError:
                errores.append(f"fila {i}: fecha_iso inválida «{e['fecha_iso']}»")
        if not e["hecho"]:
            errores.append(f"fila {i}: falta el hecho")
    if errores:
        sys.exit("No se generó nada:\n" + "\n".join(errores))

    # General
    out = cabecera("Línea de tiempo general", len(evs))
    anios = defaultdict(list)
    for e in evs:
        anios[e["fecha_iso"][:4]].append(e)
    for a in sorted(k for k in anios if k):
        out += [f"## {a}", ""] + bloque(anios[a], 3)
    if anios.get(""):
        out += ["## Sin fecha precisa", ""] + tabla(sorted(anios[""], key=clave))
    escribe("LINEA_DE_TIEMPO_general.md", out)

    # Por estado
    FED, INT, EMP = "Federal / nacional", "Internacional / corporativo", "empresa"
    est = defaultdict(list)
    for e in evs:
        estados = lista(e["estado"])
        for s in estados:
            est[s].append(e)
        if e["ambito"] in ("empresa", "internacional"):
            if not estados:
                est[INT].append(e)
        elif e["ambito"] == "federal" or not estados:
            est[FED].append(e)
    orden = sorted(k for k in est if k not in (FED, INT)) + [k for k in (FED, INT) if k in est]
    out = cabecera("Línea de tiempo por estado", len(evs),
                   " Un evento con varios estados se repite en cada uno; los federales con estado aparecen en ambas secciones.")
    out += ["| Sección | Eventos |", "|---|---|"] + [f"| {k} | {len(est[k])} |" for k in orden] + [""]
    for k in orden:
        out += [f"## {k} ({len(est[k])})", ""] + bloque(est[k], 3)
    escribe("LINEA_DE_TIEMPO_por_estado.md", out)

    # Por municipio, agrupado por estado
    ESTADO_DE = {
        "Guanajuato": ["Apaseo el Alto", "Apaseo el Grande", "Celaya", "Villagrán", "Santa Cruz de Juventino Rosas",
                       "Salamanca", "San José Iturbide", "San Luis de la Paz", "San Diego de la Unión", "Pénjamo"],
        "Querétaro": ["El Marqués", "Corregidora", "Huimilpan", "Pedro Escobedo", "San Juan del Río",
                      "Querétaro (municipio)", "Tequisquiapan"],
        "Hidalgo": ["Tula de Allende", "Nopala de Villagrán", "Huichapan", "Atitalaquia", "Atotonilco de Tula", "Tenango de Doria"],
        "Estado de México": ["Jilotepec"],
        "San Luis Potosí": ["Santa María del Río", "Villa de Reyes"],
    }
    de = {m: s for s, ms in ESTADO_DE.items() for m in ms}
    mun = defaultdict(list)
    for e in evs:
        for m in lista(e["municipio"]):
            estados = lista(e["estado"])
            s = de.get(m) or (estados[0] if len(estados) == 1 else "Estado sin asignar")
            mun[(s, m)].append(e)
    total = len({e["id"] for v in mun.values() for e in v})
    out = cabecera("Línea de tiempo por municipio", total,
                   f" De {len(evs)} eventos, {len(evs) - total} no nombran municipio y están solo en las otras dos líneas. Un evento con varios municipios se repite en cada uno.")
    out += ["| Estado | Municipio | Eventos |", "|---|---|---|"] + [f"| {s} | {m} | {len(mun[s, m])} |" for s, m in sorted(mun)] + [""]
    actual = None
    for s, m in sorted(mun):
        if s != actual:
            out += [f"## {s}", ""]
            actual = s
        out += [f"### {m} ({len(mun[s, m])})", ""] + bloque(mun[s, m], 4)
    escribe("LINEA_DE_TIEMPO_por_municipio.md", out)

    print(f"Eventos: {len(evs)}")
    print("Por estado:", ", ".join(f"{k} {len(est[k])}" for k in orden))
    print("Por municipio:", ", ".join(f"{m} {len(mun[s, m])}" for s, m in sorted(mun)))

if __name__ == "__main__":
    main()
