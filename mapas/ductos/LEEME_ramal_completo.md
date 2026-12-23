# Ramal Salamanca: trazo continuo (capa 8)

Elaborado el 23-dic-2026; revisado con imagen satelital el mismo día. Archivos: `capas/8_ramal_salamanca_completo.kml` y `.geojson` (versiones previas: `8_ramal_salamanca_completo_v1.*` y `_v2.*`).

**Advertencias.** No es un levantamiento ni un plano de obra terminada. No sirve para excavar, para linderos ni para afirmar que una parcela está o no afectada. Antes de excavar se pide localización en campo al operador. Las capas 1 a 7 no se modificaron.

## Resultado por clase de fuente (versión 3)

| Clase | km | % | v2 (km) | Qué es |
|---|---|---|---|---|
| oficial_puntos_recta | 78.48 | 67.3 | 89.15 | Puntos ASEA (diseño 2016) unidos con recta |
| atlas_riesgos_estatal | 15.94 | 13.7 | 14.52 | Capa estatal de Guanajuato (sin institución ni licencia declaradas) |
| imagen_satelital_interpretada | 9.75 | 8.4 | 0.56 | Franja digitalizada sobre imagen. **No es oficial** |
| interpolado_sin_fuente | 12.45 | 10.7 | 12.45 | Recta de relleno o empalme, sin fuente |
| oficial_vertices_PI (trazo exacto) | 0 | 0 | 0 | No existe para el ramal en lo consultado |
| **Total** | **116.63** | 100 | 116.68 | Nominal 112.861 km: sobran 3.8 km (3.3 %) |

Además hay 4.23 km de "variante sur" (franjas vistas en imagen) que van en la capa pero no se suman.

Cambios en v3: se sustituyó la recta ASEA por la franja vista en s 2.0-7.75, 10.6-13.55 y 18.4-18.85 km, y por la capa estatal en s 46.3-47.8 km (coincide con la franja). Los extremos que no se tocan quedan separados (de 4 a 98 m); no se unieron con líneas inventadas. **Corrección:** v2 decía que la franja coincidía con los puntos ASEA hacia KP 2-4 y 12-14; en arbolado la obra zigzaguea y se separa hasta 467 m de la recta.

## Revisión de imagen por tramos de 5 km

`s` es la distancia sobre la línea v2 (no es el cadenamiento KP). Imagen: Esri World Imagery (Vantor), fecha consultada en el punto medio de cada tramo. "no" significa que no se distingue franja, no que no haya ducto.

| s (km) | Franja visible | Desviación respecto de v2 | Fecha de imagen |
|---|---|---|---|
| 0-5 | sí, 2.0-5.0 km (0-2 en cultivo no) | media 191 m, máx. 467 m | 2024-01-26 |
| 5-10 | sí, 5.0-7.75; 7.75-10 en cultivo no | media 79, máx. 321 m | 2024-01-26 |
| 10-15 | sí, 10.6-13.55; 13.6-14.45 sobre la línea | media 26, máx. 125 m | 2024-01-26 |
| 15-20 | parcial: 17.6-18.2 (franja previa) y 18.4-18.85 (tenue) | hasta unos 90 m | 2024-01-26 |
| 20-25 | no | - | 2024-01-26 |
| 25-30 | no | - | 2024-01-26 |
| 30-35 | no | - | 2024-01-26 |
| 35-40 | parcial: 38.9-40 sobre el atlas | sobre la línea | 2024-01-26 |
| 40-45 | parcial: 40-41.4 sobre el atlas | sobre la línea | 2024-01-26 |
| 45-50 | parcial: 46.3-47.8 sobre el atlas; 48.3-48.6 tenue | la recta ASEA se separaba hasta unos 130 m | 2024-01-26 |
| 50-55 | parcial: tenue 50-53.2; clara 53.3-55 | sobre la línea | 2026-02-17 |
| 55-60 | no | - | 2025-05-19 |
| 60-65 | parcial: 60.75-63.3; tenue 64.2-64.8 | sobre la línea | 2026-03-20 |
| 65-70 | no | - | 2026-03-20 |
| 70-75 | no | - | 2026-04-08 |
| 75-80 | no | - | 2026-04-08 |
| 80-85 | no | - | 2026-04-21 |
| 85-90 | no | - | 2026-04-19 |
| 90-95 | no | - | 2026-03-27 |
| 95-100 | no | - | 2026-03-27 |
| 100-105 | no | - | 2025-03-13 |
| 105-110 | no | - | 2026-01-30 |
| 110-115 | no | - | 2026-01-30 |
| 115-116.6 | no (termina en estación de medición) | - | 2026-01-30 |

Huecos: KP 14.3-16.4 (Huimilpan), 32.3 al inicio de la capa estatal (Corregidora, 4.57 km), 84.6-90.1 (Juventino Rosas) y el conflicto de Celaya (KP 63-73): la imagen no muestra franja continua en ninguno. En KP 25-37 se miraron además vistas a zoom 16-17 sobre la recta y el atlas, sin franja atribuible.

El conector de KP 32.3 baja hasta el inicio de la capa estatal y luego sube: la recta ASEA y la capa estatal probablemente no describen el mismo recorrido ahí. Las variantes sur (no oficiales) tocan Charco Blanco, San Rafael, San Isidro y Loma de San Isidro; son un indicio, no una prueba.

## Desacuerdos entre fuentes

El mayor sigue siendo Celaya (KP 63.4-73.0, hasta 2.8 km). El diseño es de 2016 y en mayo de 2017 se mencionaban modificaciones (Acta 51 de Apaseo el Grande). En Cuicillos Cuates (km 65+601 a 65+701) una publicación del INAH dice que se propuso un desvío, sin constancia de que se ejecutara.

## Tramos

`s/d`: sin cadenamiento (geometría que no sale de los puntos ASEA, o corte de una recta).

| # | KP | km | Clase | Contraste con la imagen | Municipios (km) |
|---|---|---|---|---|---|
| 1 | 0.0-s/d | 2.00 | oficial_puntos_recta | parcial: inicio en estacion de medicion cercada; franja visible y coincidente en arbolado (aprox. KP 2-4 y 12-14); en cultivo no se distingue | Pedro Escobedo 2.00 |
| 2 | s/d-s/d | 5.91 | imagen_satelital_interpretada | es la propia franja | Pedro Escobedo 5.91 |
| 3 | s/d-s/d | 2.83 | oficial_puntos_recta | parcial: inicio en estacion de medicion cercada; franja visible y coincidente en arbolado (aprox. KP 2-4 y 12-14); en cultivo no se distingue | Pedro Escobedo 2.83 |
| 4 | s/d-s/d | 2.82 | imagen_satelital_interpretada | es la propia franja | Huimilpan 2.47, Pedro Escobedo 0.34 |
| 5 | s/d-14.3 | 1.19 | oficial_puntos_recta | parcial: inicio en estacion de medicion cercada; franja visible y coincidente en arbolado (aprox. KP 2-4 y 12-14); en cultivo no se distingue | Huimilpan 1.19 |
| 6 | 14.3-16.4 | 2.08 | interpolado_sin_fuente | franja no distinguible con claridad en las vistas revisadas; sigue interpolado | Huimilpan 2.08 |
| 7 | 16.4-17.2 | 0.69 | oficial_puntos_recta | franja no distinguible con claridad en las vistas revisadas | Huimilpan 0.69 |
| 8 | 17.2-17.3 | 0.11 | interpolado_sin_fuente |  | Huimilpan 0.11 |
| 9 | 17.3-17.9 | 0.56 | imagen_satelital_interpretada |  | Huimilpan 0.56 |
| 10 | 17.9-18.0 | 0.16 | interpolado_sin_fuente |  | Huimilpan 0.16 |
| 11 | 18.0-s/d | 0.05 | oficial_puntos_recta | no se ve franja en la parte revisada (aprox. KP 25-32), incluso donde la recta cruza arbolado sin desmonte: el diseño 2016 podria no ser lo construido; ver variante_sur | Huimilpan 0.05 |
| 12 | s/d-s/d | 0.46 | imagen_satelital_interpretada | es la propia franja | Huimilpan 0.46 |
| 13 | s/d-32.3 | 13.74 | oficial_puntos_recta | no se ve franja en la parte revisada (aprox. KP 25-32), incluso donde la recta cruza arbolado sin desmonte: el diseño 2016 podria no ser lo construido; ver variante_sur | Corregidora 6.29, Huimilpan 7.45 |
| 14 | 32.3-s/d | 4.57 | interpolado_sin_fuente |  | Corregidora 4.56 |
| 15 | s/d-s/d | 1.78 | atlas_riesgos_estatal | franja no distinguible con claridad en las vistas revisadas | Apaseo el Alto 1.78 |
| 16 | s/d-39.5 | 3.06 | atlas_riesgos_estatal | confirmada en partes (arbolado): la franja sigue la capa estatal y no los puntos ASEA 2016 (hasta 357 m) | Apaseo el Alto 3.06 |
| 17 | 39.5-39.5 | 0.06 | interpolado_sin_fuente |  | Apaseo el Alto 0.06 |
| 18 | 39.5-s/d | 4.29 | oficial_puntos_recta |  | Apaseo el Alto 4.29 |
| 19 | s/d-s/d | 1.42 | atlas_riesgos_estatal | coincide con la franja (s 46.3-47.8 km) | Apaseo el Alto 1.42 |
| 20 | 45.3-47.6 | 2.56 | atlas_riesgos_estatal |  | Apaseo el Alto 2.55 |
| 21 | 47.6-47.9 | 0.28 | oficial_puntos_recta |  | Apaseo el Alto 0.28 |
| 22 | 47.9-52.1 | 4.58 | atlas_riesgos_estatal |  | Apaseo el Alto 0.35, Apaseo el Grande 4.23 |
| 23 | 52.1-57.4 | 5.44 | oficial_puntos_recta |  | Apaseo el Grande 5.44 |
| 24 | 57.4-59.9 | 2.55 | atlas_riesgos_estatal |  | Apaseo el Grande 2.55 |
| 25 | 59.9-61.0 | 1.23 | oficial_puntos_recta |  | Apaseo el Grande 1.23 |
| 26 | 61.0-62.4 | 1.48 | oficial_puntos_recta |  | Apaseo el Grande 1.48 |
| 27 | 62.4-63.4 | 1.01 | oficial_puntos_recta |  | Apaseo el Grande 1.01 |
| 28 | 63.4-73.0 | 9.81 | oficial_puntos_recta | franja no distinguible con claridad en las vistas revisadas ni en la recta ASEA ni en la capa estatal: la imagen no resuelve el conflicto de Celaya | Apaseo el Grande 0.50, Celaya 9.31 |
| 29 | 73.0-79.5 | 6.74 | oficial_puntos_recta | franja no distinguible con claridad en las vistas revisadas ni en la recta ASEA ni en la capa estatal: la imagen no resuelve el conflicto de Celaya | Celaya 6.74 |
| 30 | 79.5-84.6 | 5.05 | oficial_puntos_recta |  | Celaya 2.56, Santa Cruz de Juventino Rosas 2.49 |
| 31 | 84.6-90.1 | 5.47 | interpolado_sin_fuente | franja no distinguible con claridad en las vistas revisadas; sigue interpolado | Santa Cruz de Juventino Rosas 5.47 |
| 32 | 90.1-91.3 | 1.27 | oficial_puntos_recta |  | Santa Cruz de Juventino Rosas 1.27 |
| 33 | 91.3-93.0 | 1.58 | oficial_puntos_recta |  | Santa Cruz de Juventino Rosas 0.76, Villagrán 0.82 |
| 34 | 93.0-94.1 | 1.18 | oficial_puntos_recta |  | Villagrán 1.18 |
| 35 | 94.1-95.7 | 1.70 | oficial_puntos_recta |  | Santa Cruz de Juventino Rosas 1.17, Villagrán 0.53 |
| 36 | 95.7-106.9 | 11.38 | oficial_puntos_recta |  | Salamanca 4.33, Santa Cruz de Juventino Rosas 5.87, Villagrán 1.18 |
| 37 | 106.9-110.0 | 3.11 | oficial_puntos_recta |  | Salamanca 3.11 |
| 38 | 110.0-111.3 | 1.31 | oficial_puntos_recta |  | Salamanca 1.31 |
| 39 | 111.3-112.9 | 1.12 | oficial_puntos_recta | extremo final dentro de instalacion de medicion cercada junto a la central electrica (confirma el punto, no el recorrido) | Salamanca 1.12 |

Los municipios se calcularon con los límites de OpenStreetMap (no son los oficiales de INEGI: inegi.org.mx está bloqueado para esta sesión). La tabla de control municipal de abajo se calculó con v2.

## Puntos de control con documentos municipales

| Documento | Dato del documento | Capa 8 | Diferencia |
|---|---|---|---|
| Juventino Rosas, Actas 62 y 64 (2017) | 17,164.48 m en el municipio | 17.03 km | -0.8 % (incluye 5.47 km sin fuente) |
| Corregidora, Gaceta 19 (31-jul-2018) | 11,830.18 m en el municipio; comunidades Charco Blanco, La Cueva, Puerta de San Rafael y San Rafael | 10.85 km (incluye 4.56 km sin fuente) | -8 %; el trazo no entra a Charco Blanco ni a Puerta de San Rafael. La variante sur sí toca Charco Blanco |
| Villagrán, Acta 065 (30-jun-2017) | 3,359.75 m "al norte del Municipio" | 3.71 km (atlas: 4.45) | +10 % |
| Apaseo el Grande, Acta 51 (17-may-2017) | km 58+000 a 63+000 en el municipio | KP 58 y 63 caen en Apaseo el Grande | coincide (atlas a 62 m y 18 m) |

La coincidencia de longitudes no valida la posición. Las cifras municipales son de proyecto, no de obra terminada.

## Ejidos (`../ejidos/ejidos_gto_cruce_v3.csv`; el `ejidos_ramal_capa8.csv` es de v1-v2)

Cruce geométrico contra `ejidos_base_todos.geojson`. Columnas nuevas: `m_imagen` y `m_variante_sur_no_sumada`. "Segunda fuente" del atlas significa que toca el mismo polígono, no que confirme la posición.

Cambios respecto de v1:

- **Estancia de Espejo** (Apaseo el Alto) pasa a "cruce solo por atlas estatal": se quitaron los puntos ASEA de KP 37-39.5.
- Las variantes sur (no oficiales, no sumadas) tocan **Charco Blanco** (1365 m), **San Rafael** (1323 m), **Loma de San Isidro** (688 m), **Apapátaro** (312 m), **San Isidro** (221 m), **Vegil** (192 m) y **La Cueva** (126 m). Sirven para saber dónde preguntar, no para afirmar afectación.
- Los demás ejidos no cambian de estado.

## Método

1. Puntos ASEA ya depurados de la capa 2, ordenados por KP.
2. Entre puntos separados 2 km o menos: recta (`oficial_puntos_recta`), contrastada con el atlas.
3. En huecos mayores: atlas estatal si empalma con los puntos (tres casos); si no, recta marcada `interpolado_sin_fuente`.
4. Longitudes geodésicas WGS84; distancias en UTM 14N. Se supone que las coordenadas ASEA son WGS84.
5. Imagen: mosaicos de teselas World Imagery a zoom 16-18, lectura visual y conversión píxel a latitud/longitud (Web Mercator). Precisión estimada de decenas de metros. Los mosaicos de auditoría no están en el repositorio.

## Fuentes probadas (consulta 23-dic-2026)

| Fuente | URL | Resultado |
|---|---|---|
| ASEA/SEMARNAT, resolutivo 13HI2016G0024 (oficio 1054/2016) | http://consultaspublicas.semarnat.gob.mx/dgiraDocs/documentos/hgo/resolutivos/2016/13HI2016G0024.pdf | Puntos con KP; usado (ya estaba en capa 2) |
| ASEA, oficio 1302/2016 | http://104.209.210.233/gobmx/repositorio/FRACCION_XXVII/A-09-DGA0141-ll-16-DGGTA.pdf | Cruces con coordenadas; usado desde la capa 2 (hoy el dominio está bloqueado) |
| SEMARNAT, MIA 13HI2016G0024 y modificaciones | https://consultaspublicas.semarnat.gob.mx | MIA con coordenadas tachadas; no se hallaron modificaciones con coordenadas |
| Atlas estatal de Guanajuato (ArcGIS Online), "Transporte por Ductos Gas Natural", objeto 4 | https://services9.arcgis.com/MiPNygm1rIJLIzzO/arcgis/rest/services/Transporte_por_Ductos_Gas_Natural/FeatureServer/0 | **Usado.** 79 vértices, 80.47 km, desde cerca de KP 37. Declara fuente CFE y verificación de señalamientos en Google Maps. Dice 36" (el ramal es de 24"). Publicada o modificada en oct-2026; los metadatos no declaran institución |
| Versión anterior de la misma capa (sep-2026) | https://services9.arcgis.com/MiPNygm1rIJLIzzO/arcgis/rest/services/gasnatural/FeatureServer/0 | No usada: primeros 18 km desviados 1.5-4.3 km |
| OpenStreetMap, Overpass | https://overpass-api.de (vía Firecrawl; base 2026-12-23T05:38Z) | Sin el ramal; solo instalaciones junto a Salamanca. Límites municipales usados |
| Global Energy Monitor, GGIT, ruta P7616 | https://github.com/GlobalEnergyMonitor/GOIT-GGIT-pipeline-routes (commit 41f87c3) y https://www.gem.wiki/Tula-Villa_de_Reyes_Gas_Pipeline | 43 vértices; desviación mediana 0.75 km, hasta varios km. Solo referencia |
| Corregidora, Gaceta La Pirámide 19/2018 | texto en `../../evidencia/corregidora/` | Sin coordenadas; control de longitud y ejidos. Menciona archivo SHAPE y croquis no publicados como geometría |
| Actas de Villagrán, Juventino Rosas y Apaseo el Grande | ver `DUCTOS_TC_ENERGY_expediente.md` | Solo control |
| CRE/CNE, permiso G/19988/TRA/2017 | https://drive.cne.gob.mx/Drive/ObtenerPermiso/?id=MDU0ZDcwMDUtNDE2MS00YTBjLTIyNDYxLTNhYWNlOTQxZTVhMQ== | Sin trayecto ni coordenadas |
| Atlas municipal de Celaya | https://services9.arcgis.com/fp5f46XvVGKIUi0R/arcgis/rest/services/Celaya_Pel_Restantes/FeatureServer | Capas de gas local y PEMEX; no el ramal |
| Capas de Corregidora y Querétaro en ArcGIS Online | búsqueda en ArcGIS Online | Sin el ramal |
| NACEI (mapa de infraestructura de Norteamérica) | búsqueda y consulta de su servicio de mapas | Gasoductos sin línea utilizable |
| Geocomunes | https://geocomunes.org/mapas/ (vía Firecrawl) | Solo imágenes; sin geometría del ramal |
| Programas municipales de desarrollo urbano y ordenamiento (Celaya, Apaseo el Grande, Salamanca, Villagrán, Juventino Rosas) | búsqueda web | No se localizó plano con el ramal (búsqueda no exhaustiva) |
| SENER, Atlas Nacional de Riesgos | - | No consultados |
| datos.gob.mx | https://datos.gob.mx | El propio sitio responde 403; no se rodeó |
| Esri World Imagery (consulta 23-dic-2026) | https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer | **Usada.** Fechas en puntos de muestra: 2024-01-26/31 (Querétaro a Apaseo), 2025-12-11 (centro de Corregidora), 2026-04-08 (Celaya), 2026-03-27 (Juventino Rosas), 2026-01-30 (Salamanca); las fechas pueden variar dentro de cada zona |
| OpenStreetMap API 0.6 (cajas pequeñas a lo largo del ramal) | https://api.openstreetmap.org/api/0.6/map | Sin ducto, válvulas ni marcadores del ramal; solo instalaciones y ductos junto a los extremos |
| CENAGAS | https://www.gob.mx/cenagas | Sin mapa, visor ni KMZ localizado |
| IPLANEG/SEIEG Guanajuato | https://iplaneg.guanajuato.gob.mx/seieg/ | El visor enlazado (geoinfo.iplaneg.net) no respondió; no se revisaron todas las subpáginas |

**Sin respuesta o bloqueados:** overpass-api.de, www.cre.gob.mx, www.atlasnacionalderiesgos.gob.mx, geoinfo.iplaneg.net, tiles.maps.eox.at, wayback.maptiles.arcgis.com. www.gem.wiki y geocomunes.org rechazan el acceso automatizado. No se rodeó ningún bloqueo en esta revisión.

## Licencias y atribución

- OpenStreetMap: © colaboradores de OpenStreetMap, ODbL 1.0 (límites municipales).
- Global Energy Monitor, datos de rastreadores: CC BY 4.0 (el texto de la wiki es CC BY-NC-SA).
- Imagen: Esri World Imagery; fuente: Esri, Vantor (antes Maxar) y la comunidad de usuarios GIS. Se usó solo como referencia visual; no se redistribuyen teselas. Antes de publicar la geometría interpretada, revisar los términos de Esri.
- Atlas estatal de Guanajuato: **sin licencia declarada**. Confirmar permiso antes de redistribuir la capa 8 o `fuentes/`.
- Documentos ASEA, SEMARNAT y municipales: documentos públicos; citar el oficio.

## Para mejorar

1. Pedir a ASEA por transparencia los planos o coordenadas del cambio de uso de suelo forestal y las modificaciones del resolutivo para el ramal.
2. Pedir a Corregidora el archivo SHAPE y el croquis citados en la Gaceta 19/2018 (cubre el hueco KP 32-37 y permitiría comprobar la variante sur).
3. Recorrido en campo (postes señalizadores) en Corregidora, Celaya y Juventino Rosas, o imagen de fecha de obra (2019-2020), donde la franja aún estaría fresca.
