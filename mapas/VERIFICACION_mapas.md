# Verificación de los mapas (23-dic-2026)

**Ninguna capa sirve para excavar, para linderos ni para afirmar que una parcela está afectada.** Ninguna está "al 100 % verificada" contra obra construida: no existe en lo consultado un plano de obra terminada.

## Porcentaje por clase de fuente

"Atlas" es la capa estatal de Guanajuato: oficial en apariencia, simplificada y sin institución declarada; por eso va aparte.

| Capa | Tamaño | Oficial exacta | Puntos de diseño | Atlas | Colaborativo | Imagen | Sin fuente |
|---|---|---|---|---|---|---|---|
| 1 Vértices PI | 129.3 km | 100 | 0 | 0 | 0 | 0 | 0 |
| 2 Puntos con recta | 199.9 km (con cortes) | 0 | 100 | 0 | 0 | 0 | 0 |
| 3 OSM principal | 290.5 km | 0 | 0 | 0 | 100 | 0 | 0 |
| 4 Instalaciones | 18 puntos | 0 | 100 | 0 | 0 | 0 | 0 |
| 5 Tamazunchale | 133.6 km | 0 | 0 | 0 | 100 | 0 | 0 |
| 6 Puntos de cruce | 390 puntos | 0 | 100 | 0 | 0 | 0 | 0 |
| 7 Polígonos forestales SLP | 10 polígonos | 100 (oficio) | 0 | 0 | 0 | 0 | 0 |
| 8 Ramal Salamanca v3 | 116.63 km | 0 | 67.3 | 13.7 | 0 | 8.4 | 10.7 |
| 9 Principal compuesto | 316.95 km | 40.8 | 1.9 | 0 | 57.3 | 0 | 0 (empalmes sin unir) |
| Ejidos GTO v3 | 354 polígonos | no aplica | no aplica | no aplica | no aplica | no aplica | no aplica |

Ejidos: el perímetro es del RAN republicado por SEMARNAT (referencia, sin valor legal), no contrastado con el RAN directo.

## Qué se verificó, con qué y cuándo (todo el 23-dic-2026)

| Capa | Verificación | Límite |
|---|---|---|
| 1 | Longitudes contra el oficio 1302/2016 (66.035 y 63.235 km); contra OSM, mediana 7 y 6 m | El servidor del oficio está bloqueado hoy; se usó la extracción anterior |
| 2 | Contra OSM: tramo central, mediana 233-291 m; Tula, 313 m | Diseño 2016, no obra |
| 3 | Contra PI (arriba) | Colaborativo, vías sin nombre |
| 4, 6 | Extracción de oficios ASEA 1054 y 1302 | No se comprobaron en imagen una por una |
| 5 | Ninguna nueva | |
| 7 | Sin cambio; ver `ductos/LEEME_poligonos_forestales.md` | |
| 8 | Todo el recorrido en imagen por tramos de 5 km; detalle en `ductos/LEEME_ramal_completo.md` | La franja no se ve en cultivo; precisión de unos 20 m |
| 9 | PI contra OSM; imagen solo en los primeros 18 km | El resto del principal no se revisó en imagen |
| Ejidos | Cruce geométrico | Sin contraste RAN |
| Todos los KML/GeoJSON | Abren, coordenadas en rango, sin geometrías inválidas ni líneas autointersectadas, menos de 5 MB y de 2,000 elementos | |

## Longitud del ramal contra 112.861 km nominales

Total 116.63 km (+3.8 km, 3.3 %): puntos con recta 78.48, atlas 15.94, imagen 9.75, sin fuente 12.45. El exceso se debe en parte al conector de Corregidora; no se ajustó.

## Lo que impide llegar al 100 %

| Falta | Fuente que lo resolvería | Estado |
|---|---|---|
| Trazo construido del ramal (KP 14.3-16.4, 32.3-37, 84.6-90.1, Celaya 63-73) | Planos o KMZ as-built: solicitud de transparencia a ASEA y CNE | [El PDF público del permiso G/19988/TRA/2017](https://drive.cne.gob.mx/Drive/ObtenerPermiso/?id=MDU0ZDcwMDUtNDE2MS00YTBjLTIyNDYxLTNhYWNlOTQxZTVhMQ==) menciona anexos con planos pero no los incluye |
| Corregidora | Archivo SHAPE y croquis citados en la Gaceta 19/2018 | No publicados como geometría |
| Coordenadas de diseño completas | [MIA 13HI2016G0024](https://consultaspublicas.semarnat.gob.mx) sin tachar | Coordenadas tachadas |
| Oficio de modificación | [ASEA 1302/2016](http://104.209.210.233/gobmx/repositorio/FRACCION_XXVII/A-09-DGA0141-ll-16-DGGTA.pdf) | Servidor bloqueado |
| Límites municipales oficiales | INEGI, Marco Geoestadístico | inegi.org.mx y gaia: 403; datos.gob.mx: 403 |
| Contraste de ejidos | RAN / PHINA | Conexión cortada o 403 |
| Capas estatales de ductos | IPLANEG (geoinfo.iplaneg.net), SMAOT | 403 y conexión cortada |
| Otras | geomaticasig1.semarnat.gob.mx y services9.arcgis.com (403 hoy), overpass-api.de (cortado), www.cre.gob.mx y www.asea.gob.mx (502) | No se rodeó ningún bloqueo |

Permiso: Tula-Villa de Reyes es G/19988/TRA/2017; G/19897/TRA/2017 corresponde a Tuxpan-Tula según el expediente del repositorio.

## Atribución

OpenStreetMap: © colaboradores de OpenStreetMap, ODbL. Imagen: Esri, Vantor y comunidad GIS (solo referencia visual). Atlas de Guanajuato: sin licencia declarada; confirmar antes de redistribuir las capas 8 y los KML derivados.

## Orden en el teléfono

Importar en Google My Maps (desde computadora) los archivos de `google_my_maps/`, uno por capa: 01 ramal, 02 principal, 03 instalaciones, 04 ejidos GTO, 05 ejidos otros estados, 06 forestales SLP, 07 puntos de cruce, 08 otro ducto, 09 variantes. Luego el mapa se abre en la app Google Maps de Android: Tú (o Guardados) > Mapas.
