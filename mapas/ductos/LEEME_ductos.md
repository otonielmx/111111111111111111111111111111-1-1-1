# Capa de ductos TGNH (generada 2026-12-23)

Archivos: `ductos_TGNH.kml`, `ductos_TGNH.geojson`, `capas/*.kml` (una por nivel), `fuentes/`.

## Qué es y qué no es
- Las coordenadas oficiales son del trazo **autorizado** por ASEA en 2016 (resolutivo 1054/2016 y modificación 1302/2016). No son un levantamiento de la obra construida y puede haber cambios posteriores (no se buscaron a fondo ni se obtuvieron oficios posteriores a 2016 con coordenadas).
- No sirve para excavar ni para definir linderos o afectaciones de una parcela.
- No incluye nombres de propietarios ni ejidatarios.

## Niveles (carpetas)
| Carpeta | Precisión | Cobertura |
|---|---|---|
| 1 | Vértices oficiales (PI), trazo exacto autorizado | 129.3 km: PI 17-231 (66.03 km; oficio: 66.035) y PI 388-672 (63.24 km; oficio: 63.235) |
| 2 | Puntos oficiales unidos con recta (aproximado; solo si están a 2 km o menos) | Inicio en Tula 18.1 km; parte central 89.6 km; Ramal Salamanca 92.2 km (de 112.9) |
| 3 | OpenStreetMap, colaborativo (ODbL, "© colaboradores de OpenStreetMap") | 290.5 km de Tula-Villa de Reyes. No incluye el Ramal |
| 4 | Instalaciones oficiales (predios, válvulas) | 18 puntos |
| 5 | Otros ductos, OSM | Tamazunchale (hacia El Sauz), 133.6 km |
| 6 | Cruces oficiales (caminos, ríos, etc.) para verificar | 390 puntos |

Para ver el trazo principal use la carpeta 1 donde exista y la 3 en lo demás. Para el Ramal solo hay carpetas 2, 4 y 6.

## Contraste entre fuentes
- PI oficiales contra OSM: mediana 7 m (tramo 1; 71% a menos de 50 m, 9% a más de 500 m) y 6 m (tramo 2; 89% a menos de 50 m, 1% a más de 500 m). Diferencias mayores: PI 42-72 (hasta 2.9 km, zona Jilotepec), PI 17-18, 435-438 y 672 (predio Villa de Reyes).
- Parte central de la carpeta 2 contra OSM: mediana 291 m y 38% a más de 500 m. Los puntos son del diseño de septiembre de 2016; OSM probablemente refleja mejor lo construido, pero no está verificado.

## Municipios por nivel (según las tablas de cruces del oficio 1302)
- PI: Tula de Allende, Jilotepec, Nopala de Villagrán, Huichapan, San Juan del Río, San Luis de la Paz, Santa María del Río, Villa de Reyes.
- Puntos con recta, principal: Tula de Allende, San Juan del Río, Pedro Escobedo, El Marqués, Querétaro, San José Iturbide, San Luis de la Paz, San Diego de la Unión.
- Ramal: Pedro Escobedo, Huimilpan, Corregidora, Apaseo el Alto, Apaseo el Grande, Celaya, Santa Cruz de Juventino Rosas, Villagrán, Salamanca.
- No se validó contra polígonos municipales de INEGI.

## Huecos
- Carpeta 2: hay cortes donde los puntos distan más de 2 km. Ramal: KP 14.3-16.4, 32.3-37.2, 45.3-47.6, 47.9-52.1, 57.3-59.8, 84.6-87.9, 87.9-90.1. Principal: KP 13.9-16.7 y 20 cortes entre KP 87 y 233 (lista completa en `trabajo/stats.json`). KP según el diseño original.
- OSM: faltan los primeros 18 km aprox. desde el predio de Tula, un corte de 6.5 km (ways 1212408279 a 1212408282) y otro de 0.9 km (1212408341 a 1212408345).

## Depuración aplicada
- PI 230 omitido (repite las coordenadas del PI 206) y cruce P-505-2 omitido (error evidente en Y).
- Se quitaron de las líneas de la carpeta 2 los puntos que formaban picos o quedaban lejos del eje (lista en `trabajo/build.log`); siguen en la carpeta 6, salvo P-505-2.
- 3 válvulas del diseño original llevan AVISO (a 572 m, 940 m y 31 km del trazo modificado).

## Importar en Google My Maps
1. Entrar a google.com/mymaps y elegir "Crear un mapa nuevo".
2. En la capa vacía, "Importar" y subir `capas/1_...kml`.
3. "Añadir capa", "Importar", y repetir con las demás (máximo 10 capas; todas cumplen 5 MB y 2,000 elementos).
4. Alternativa: importar `ductos_TGNH.kml` completo, o abrirlo en Google Earth, que conserva las carpetas.
Si My Maps no respeta colores, cambiarlos en "Estilo uniforme" de cada capa.

## Fuentes
- ASEA/UGI/DGGTA/1054/2016: http://consultaspublicas.semarnat.gob.mx/dgiraDocs/documentos/hgo/resolutivos/2016/13HI2016G0024.pdf
- ASEA/UGI/DGGTA/1302/2016: http://104.209.210.233/gobmx/repositorio/FRACCION_XXVII/A-09-DGA0141-ll-16-DGGTA.pdf
- OpenStreetMap, API 0.6 (`fuentes/OSM_ways.json`), consultado 2026-12-23. La atribución a Tula-Villa de Reyes es por coincidencia geográfica; las vías no tienen nombre.

## No abrió o no se revisó
- Estudio MIA 13HI2016G0024.pdf (supera 50 MB): es donde habría más vértices de los tramos sin modificar.
- Overpass API (error 502).
- No se encontró en la búsqueda una capa oficial descargable del ducto.
- Tuxpan-Tula y Sur de Texas-Tuxpan: no se buscaron trazos.
- El oficio ASEA/UGI/DGGPI/2272/2018 se revisó: son polígonos de caminos de acceso, no el trazo.

## Fuentes pendientes (URL exacta)
- Estudio MIA, no abrió (supera 50 MB): http://consultaspublicas.semarnat.gob.mx/dgiraDocs/documentos/hgo/estudios/2016/13HI2016G0024.pdf
- Overpass API, dio error 502 (serviría para buscar más vías, incluido el Ramal): https://overpass-api.de/api/interpreter
- Sin revisar a fondo (posibles cambios posteriores del trazo): https://www.cfenergia.com/wp-content/uploads/2023/04/Conflictos-econo%CC%81micos-ambientales-sociales-y-culturales-entorno-al-Gasoducto-Tula-Villa-de-Reyes-.pdf
- Sin abrir (referencia esquemática): https://www.gem.wiki/Tula-Villa_de_Reyes_Gas_Pipeline

## Capa 9: ducto principal compuesto (23-dic-2026)

`capas/9_ducto_principal_compuesto.{kml,geojson}`. Orden de preferencia: vértices PI oficiales; donde no los hay, OpenStreetMap (ODbL, © colaboradores de OpenStreetMap); en los huecos de Tula, puntos oficiales unidos con recta. Total 316.95 km: PI 129.29 (40.8 %), OSM 181.66 (57.3 %), puntos con recta 6.0 (1.9 %).

- Primeros 18 km: se usan las vías OSM nuevas 1479105811 y 1528372937 (sin nombre ni sustancia; la atribución es por posición, con franja visible a lo largo de parte de ellas). Los vértices ASEA de ese tramo quedan a una mediana de 313 m.
- Los dos cortes de OSM (6.5 y 0.9 km) y los 20 cortes de la carpeta 2 quedan cubiertos por PI u OSM.
- Contraste: PI contra OSM, mediana 7 y 6 m; vértices de diseño del tramo central contra OSM, mediana 233 m.
- La longitud supera en 15.7 km a la oficial modificada (301.252 km, oficio 1302/2016). No se explicó la diferencia; no usar la capa para medir.
- Los empalmes entre fuentes distintas no se unieron (separaciones de 170 m a 1.2 km junto a Tula y en el extremo norte).

## Archivo para teléfono

`../google_my_maps/`: nueve KML numerados en orden de uso, con la fuente y el nivel de confianza en cada elemento. Ver `../VERIFICACION_mapas.md`.
