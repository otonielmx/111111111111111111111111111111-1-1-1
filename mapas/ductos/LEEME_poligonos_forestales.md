# Polígonos forestales autorizados, San Luis de la Paz (generada 2026-12-23)

Archivos: `capas/7_poligonos_forestales_SLPaz_ASEA1494-18.kml` y `.geojson`.

## Fuente
[OFICIAL] Oficio ASEA/UGI/DGGPI/1494/18 (bitácora 09/DSA0025/04/18, 24-jul-2018), Término I: 10 polígonos, "coordenadas UTM, Datum WGS84, Zona 14". http://104.209.210.233/gobmx/2018/3er_T/A73/FI_201809/j/A-09-DSA0025-04-18-DGGPI.pdf

**Advertencia:** las coordenadas provienen de texto reconocido por máquina (`evidencia/guanajuato/ASEA_1494-18_..._texto.md`) y no se cotejaron contra la imagen del PDF.

## Método y comprobaciones
- 67 vértices; conversión con pyproj de EPSG:32614 a EPSG:4326; anillos cerrados.
- Superficie calculada de los vértices: 4.424124 ha, frente a 4.4241 ha que autoriza el oficio. Sin autointersecciones.
- Los vértices quedan a 51 m o menos del trazo de OpenStreetMap (nivel 3, colaborativo, no oficial). Respecto de los puntos oficiales de 2016 unidos con recta (nivel 2), la distancia máxima va de 130 a 1,321 m. No hay tramo PI oficial en la zona de los polígonos.
- Latitud 21.1586 a 21.3099; longitud -100.4991 a -100.5886. Los polígonos 1 a 3 quedan al sur de 21.2; la geocodificación inversa de OpenStreetMap (Nominatim) del punto 21.1591, -100.4995 devuelve San Luis de la Paz. No se validó contra límites de INEGI.

## Límites
- La superficie por polígono es cálculo propio.
- El tipo de vegetación (Mezquital y Pastizal natural) se da para el conjunto; no se atribuye a cada polígono.
- El oficio no relaciona polígonos con predios: es un elemento por polígono, no por predio.
- Son áreas de cambio de uso de suelo forestal, no linderos de parcelas ni el derecho de vía completo. Sin nombres de personas.
