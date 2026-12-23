#!/usr/bin/env python3
"""Cruce de ductos con núcleos agrarios y generación de KML/GeoJSON/CSV.

Uso:  python3 -I cruce_ductos_ejidos.py ejidos_base_todos.geojson ductos_TGNH.geojson [--salida DIR]
Requiere: shapely>=2, pyproj.
Capas de ductos: la propiedad "capa" empieza por 1 (vértices PI oficiales), 2 (puntos oficiales
unidos con recta) o 3 (OpenStreetMap). Las demás (instalaciones, otros ductos) se ignoran.
"""
import argparse, csv, json, os, collections
from xml.sax.saxutils import escape
import shapely
from shapely.geometry import shape, mapping
from shapely.ops import unary_union
from pyproj import Transformer

FUENTE = ("Perimetrales de los núcleos agrarios certificados, Registro Agrario Nacional (RAN), "
          "republicada en el servidor ArcGIS de SEMARNAT")
URL = "https://geomaticasig1.semarnat.gob.mx/arcgis/rest/services/apsDev/Temas_rio_Tula/MapServer/89"
CORTE = ("fecha de corte no declarada en la capa; un servicio hermano del mismo servidor la titula "
         "\"2024\". Consultada el 2026-12-23")
AVISO = "El perimetral del RAN es referencia cartográfica; no es deslinde ni tiene valor legal."
CERCA_M = 500
T = Transformer.from_crs(4326, 32614, always_xy=True)

def utm(g):
    return shapely.transform(g, lambda x, y: T.transform(x, y), interleaved=False)

def cargar_ductos(ruta):
    L = collections.defaultdict(list)
    for f in json.load(open(ruta, encoding="utf-8"))["features"]:
        capa = str(f["properties"].get("capa", ""))[:1]
        if capa in ("1", "2", "3") and "LineString" in f["geometry"]["type"]:
            ramal = "ramal" if "Ramal" in f["properties"].get("name", "") else "troncal"
            L[(capa, ramal)].append(utm(shape(f["geometry"])))
    if not L:
        raise SystemExit("No hay líneas de capas 1-3 en el archivo de ductos")
    u = lambda c: unary_union([g for (k, _), v in L.items() if k == c for g in v])
    pi, recta, osm = u("1"), u("2"), u("3")
    # Trazo compuesto: PI oficial; donde no hay, OSM; donde no hay ni OSM, unión recta.
    comp = unary_union([pi, osm.difference(pi.buffer(150)),
                        recta.difference(unary_union([pi, osm]).buffer(400))])
    ramal = unary_union([g for (_, r), v in L.items() if r == "ramal" for g in v])
    troncal = unary_union([g for (_, r), v in L.items() if r == "troncal" for g in v])
    return pi, recta, osm, comp, ramal, troncal

def cruzar(p, g, d):
    pi, recta, osm, comp, ramal, troncal = d
    m = lambda line: round(g.intersection(line).length)
    mpi, mrec, mosm, mc = m(pi), m(recta), m(osm), m(comp)
    dist = round(min(g.distance(x) for x in (comp, pi, recta, osm) if not x.is_empty))
    if max(mpi, mrec, mosm, mc) > 0:
        if mc == 0:
            estado, conf = "posible", "solo una versión secundaria del trazo lo toca"
        else:
            estado = "sí"
            if mpi:
                conf = "vértices PI oficiales"
            elif mosm and mrec:
                conf = "coinciden OSM y puntos oficiales (aproximado)"
            elif mosm:
                conf = "solo OSM (aproximado)"
            else:
                estado = "probable"
                conf = ("solo unión recta de puntos oficiales (muy aproximado; desviación mediana ~225 m "
                        "y hasta >1 km frente a OSM/PI donde pudo compararse)")
    else:
        estado, conf = ("a menos de 500 m" if dist <= CERCA_M else "no"), ""
    tramo = ""
    if estado != "no":
        t = [n for n, l in (("troncal", troncal), ("ramal Salamanca", ramal))
             if not l.is_empty and g.distance(l) <= CERCA_M]
        tramo = " y ".join(t)
    p.update(cruza_ducto=estado, metros_cruce_estimados=mc, metros_pi_oficial=mpi,
             metros_recta_puntos_oficiales=mrec, metros_osm=mosm, distancia_min_m=dist,
             tramo=tramo, precision_cruce=conf)

def descripcion(p):
    t = [f"Tipo: {p['tipo']}", f"Municipio: {p['municipio']}, {p['estado']}",
         f"Clave única RAN: {p['clave_unica_ran']}",
         f"Superficie calculada del polígono: {p['superficie_ha_calculada']:,.1f} ha (no es la superficie legal)",
         f"Programa de certificación: {p['programa_certificacion']}"]
    if p["cruza_ducto"] in ("sí", "probable", "posible"):
        t.append(f"Ducto: {p['cruza_ducto'].upper()} ({p['tramo']}), ~{p['metros_cruce_estimados']} m estimados. "
                 f"Precisión: {p['precision_cruce']}. PI oficial {p['metros_pi_oficial']} m; "
                 f"recta entre puntos {p['metros_recta_puntos_oficiales']} m; OSM {p['metros_osm']} m")
    elif p["cruza_ducto"] != "no":
        t.append(f"Ducto: no cruza; a ~{p['distancia_min_m']} m ({p['tramo']})")
    if not p["en_lista_corredor"]:
        t.append("Nota: municipio fuera de la lista del corredor; incluido por cercanía al trazo")
    t += [f"Fuente: {FUENTE}", URL, f"Corte: {CORTE}", f"Advertencia: {AVISO}"]
    return "<br>".join(escape(x) for x in t)

# color KML = aabbggrr
ESTILOS = {"cruza": ("ff0000ff", "730000ff", 3), "probable": ("ff0050ff", "660050ff", 2.5), "posible": ("ff00a5ff", "6600a5ff", 2),
           "cerca": ("ff00ffff", "5500ffff", 2), "Ejido": ("ff2e7d32", "3350af4c", 1),
           "Comunidad": ("ffa2367b", "33b0279c", 1)}

def estilo(p):
    return {"sí": "cruza", "probable": "probable", "posible": "posible", "a menos de 500 m": "cerca"}.get(
        p["cruza_ducto"], "Comunidad" if p["tipo"] == "Comunidad" else "Ejido")

def anillo(r):
    return "<LinearRing><coordinates>" + " ".join(f"{x:.6f},{y:.6f}" for x, y, *_ in r.coords) + \
           "</coordinates></LinearRing>"

def poligono(g):
    return "<Polygon><outerBoundaryIs>" + anillo(g.exterior) + "</outerBoundaryIs>" + "".join(
        "<innerBoundaryIs>" + anillo(i) + "</innerBoundaryIs>" for i in g.interiors) + "</Polygon>"

def kml(ruta, titulo, feats):
    o = ['<?xml version="1.0" encoding="UTF-8"?>\n<kml xmlns="http://www.opengis.net/kml/2.2"><Document>',
         f"<name>{escape(titulo)}</name>"]
    for k, (linea, relleno, ancho) in ESTILOS.items():
        o.append(f'<Style id="{k}"><LineStyle><color>{linea}</color><width>{ancho}</width></LineStyle>'
                 f'<PolyStyle><color>{relleno}</color></PolyStyle></Style>')
    for g, p in feats:
        partes = list(g.geoms) if g.geom_type == "MultiPolygon" else [g]
        geo = poligono(partes[0]) if len(partes) == 1 else \
            "<MultiGeometry>" + "".join(map(poligono, partes)) + "</MultiGeometry>"
        marca = {"sí": "[CRUZA] ", "probable": "[CRUCE PROBABLE] ", "posible": "[POSIBLE] ", "a menos de 500 m": "[<500 m] "}.get(p["cruza_ducto"], "")
        o.append(f"<Placemark><name>{escape(marca + p['nombre'])} ({escape(p['municipio'])})</name>"
                 f"<description><![CDATA[{descripcion(p)}]]></description>"
                 f"<styleUrl>#{estilo(p)}</styleUrl>{geo}</Placemark>")
    o.append("</Document></kml>")
    open(ruta, "w", encoding="utf-8").write("\n".join(o))

def main():
    a = argparse.ArgumentParser()
    a.add_argument("ejidos"); a.add_argument("ductos"); a.add_argument("--salida", default=None)
    x = a.parse_args()
    out = x.salida or os.path.dirname(os.path.abspath(x.ejidos))
    d = cargar_ductos(x.ductos)
    sel = []
    for f in json.load(open(x.ejidos, encoding="utf-8"))["features"]:
        g, p = shape(f["geometry"]), f["properties"]
        gm = utm(g)
        p["superficie_ha_calculada"] = round(gm.area / 1e4, 1)
        cruzar(p, gm, d)
        if p["en_lista_corredor"] or p["cruza_ducto"] != "no":
            sel.append((g, p))
    sel.sort(key=lambda s: (s[1]["estado"] != "Guanajuato", s[1]["estado"], s[1]["municipio"], s[1]["nombre"]))
    for nombre, feats in (("guanajuato", [s for s in sel if s[1]["estado"] == "Guanajuato"]),
                          ("otros_estados", [s for s in sel if s[1]["estado"] != "Guanajuato"])):
        base = os.path.join(out, "ejidos_corredor_" + nombre)
        kml(base + ".kml", "Núcleos agrarios del corredor: " + nombre.replace("_", " "), feats)
        json.dump({"type": "FeatureCollection", "features": [
            {"type": "Feature", "geometry": mapping(g),
             "properties": dict(p, fuente=FUENTE, url_fuente=URL, corte=CORTE, advertencia=AVISO)}
            for g, p in feats]}, open(base + ".geojson", "w", encoding="utf-8"), ensure_ascii=False)
    cols = ["estado", "municipio", "nombre", "tipo", "clave_unica_ran", "programa_certificacion",
            "superficie_ha_calculada", "cruza_ducto", "tramo", "metros_cruce_estimados", "metros_pi_oficial",
            "metros_recta_puntos_oficiales", "metros_osm", "distancia_min_m", "precision_cruce", "en_lista_corredor"]
    with open(os.path.join(out, "ejidos_corredor.csv"), "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, cols, extrasaction="ignore"); w.writeheader()
        w.writerows(p for _, p in sel)
    c = collections.Counter((p["estado"], p["municipio"]) for _, p in sel)
    for k, v in sorted(c.items()):
        q = collections.Counter(p["cruza_ducto"] for _, p in sel if (p["estado"], p["municipio"]) == k)
        print(k, v, dict(q))
    print("total", len(sel), collections.Counter(p["cruza_ducto"] for _, p in sel),
          collections.Counter(p["tipo"] for _, p in sel))

if __name__ == "__main__":
    main()
