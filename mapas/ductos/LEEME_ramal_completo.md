# Ramal Salamanca: trazo continuo (capa 8)

Elaborado el 23-dic-2026; revisado con imagen satelital el mismo día. Archivos: `capas/8_ramal_salamanca_completo.kml` y `.geojson` (versión previa: `8_ramal_salamanca_completo_v1.*`).

**Advertencias.** No es un levantamiento ni un plano de obra terminada. No sirve para excavar, para linderos ni para afirmar que una parcela está o no afectada. Antes de excavar se pide localización en campo al operador. Las capas 1 a 7 no se modificaron.

## Resultado por clase de fuente

| Clase | km | v1 | Qué es |
|---|---|---|---|
| oficial_puntos_recta | 89.15 | 92.23 | Puntos ASEA (diseño 2016) unidos con recta |
| atlas_riesgos_estatal | 14.52 | 9.68 | Capa estatal de Guanajuato (sin institución ni licencia declaradas) |
| imagen_satelital_interpretada | 0.56 | 0 | Franja digitalizada sobre imagen. **No es oficial** |
| interpolado_sin_fuente | 12.45 | 12.31 | Recta de relleno o empalme, sin fuente |
| **Total** | **116.68** | 114.21 | Nominal 112.861 km: sobran 3.8 km (3.4 %) |

El exceso creció porque el conector de KP 32.3 baja hasta el inicio de la capa estatal y luego sube. Es señal de que la recta ASEA y la capa estatal no describen el mismo recorrido ahí.

Además hay **4.23 km de "variante sur"** (franjas vistas en imagen) que van en la capa pero **no se suman** al trazo.

## Qué mostró la imagen

- **Extremos:** el inicio (Querétaro) y el final (Salamanca, junto a la central eléctrica) caen dentro de instalaciones de medición cercadas. Confianza alta en esos dos puntos.
- **Arbolado:** donde el ducto cruza monte se ve un desmonte de 35 a 45 m. Coincide con los puntos ASEA hacia KP 2-4 y 12-14. En parcelas cultivadas casi nunca se distingue.
- **KP 37-39.5 (Apaseo el Alto):** la franja sigue en partes la capa estatal y no los puntos ASEA 2016 (hasta 357 m). Se cambió a la capa estatal.
- **KP 17.3-17.9 (Huimilpan):** franja hasta unos 90 m al norte de la recta; digitalizada.
- **KP 25-37 (Huimilpan y Corregidora):** no se vio franja sobre la recta ASEA en las partes revisadas, ni donde cruza arbolado. Hay franjas 2 a 4 km al sur: variante A (desmonte en arbolado, confianza media), B (clara en su extremo poniente, dudosa en el resto, donde puede ser un camino; baja) y corredores tenues más al poniente (C y D, baja; D atraviesa un fraccionamiento y podría ser de otra obra). Las variantes tocan polígonos de Charco Blanco, San Rafael, San Isidro y Loma de San Isidro, que la Gaceta 19/2018 de Corregidora lista y el trazo ASEA no. Es un indicio fuerte, no una prueba: las franjas no se pudieron enlazar entre sí ni con puntos conocidos.
- **Celaya, KP 63-73:** **la imagen no confirma ni los puntos ASEA 2016 ni la capa estatal.** Se conservan los puntos ASEA y el conflicto sigue abierto.
- **Juventino Rosas, KP 84.6-90.1:** sin franja distinguible; sigue interpolado.
- **KP 14.3-16.4:** sin franja distinguible con continuidad; sigue interpolado.

Alcance de la revisión: huecos, Celaya, Corregidora y extremos. Los demás tramos no se revisaron de forma sistemática.

## Huecos sin fuente

| KP | km | Observación |
|---|---|---|
| 14.3-16.4 | 2.08 | Huimilpan |
| 32.3 al inicio de la capa estatal | 4.57 | Corregidora. Probablemente mal colocado; ver variante sur |
| 84.6-90.1 | 5.47 | Juventino Rosas. La capa estatal pasa cerca pero no empalma |
| empalmes cortos | 0.34 | Junto a KP 17 y 39.5 |

## Desacuerdos entre fuentes

El mayor sigue siendo Celaya (KP 63.4-73.0, hasta 2.8 km). El diseño es de 2016 y en mayo de 2017 se mencionaban modificaciones (Acta 51 de Apaseo el Grande). En Cuicillos Cuates (km 65+601 a 65+701) una publicación del INAH dice que se propuso un desvío, sin constancia de que se ejecutara.

## Tramos

`s/d`: sin cadenamiento, porque la geometría no sale de los puntos ASEA.

| # | KP | km | Clase | Contraste con la imagen | Municipios (km) |
|---|---|---|---|---|---|
| 1 | 0.0-14.3 | 14.76 | oficial_puntos_recta | parcial: inicio en estacion de medicion cercada; franja visible y coincidente en arbolado (aprox. KP 2-4 y 12-14); en cultivo no se distingue | Huimilpan 3.82, Pedro Escobedo 10.93 |
| 2 | 14.3-16.4 | 2.08 | interpolado_sin_fuente | franja no distinguible con claridad en las vistas revisadas; sigue interpolado | Huimilpan 2.08 |
| 3 | 16.4-17.2 | 0.69 | oficial_puntos_recta | franja no distinguible con claridad en las vistas revisadas | Huimilpan 0.69 |
| 4 | 17.2-17.3 | 0.11 | interpolado_sin_fuente | no revisado de forma sistemática | Huimilpan 0.11 |
| 5 | 17.3-17.9 | 0.56 | imagen_satelital_interpretada | franja vista (2024-01-26, confianza medio) | Huimilpan 0.56 |
| 6 | 17.9-18.0 | 0.16 | interpolado_sin_fuente | no revisado de forma sistemática | Huimilpan 0.16 |
| 7 | 18.0-32.3 | 14.26 | oficial_puntos_recta | no se ve franja en la parte revisada (aprox. KP 25-32), incluso donde la recta cruza arbolado sin desmonte: el diseño 2016 podria no ser lo construido; ver variante_sur | Corregidora 6.29, Huimilpan 7.97 |
| 8 | 32.3-s/d | 4.57 | interpolado_sin_fuente | no revisado de forma sistemática | Corregidora 4.56 |
| 9 | s/d-s/d | 1.78 | atlas_riesgos_estatal | franja no distinguible con claridad en las vistas revisadas | Apaseo el Alto 1.78 |
| 10 | s/d-39.5 | 3.06 | atlas_riesgos_estatal | confirmada en partes (arbolado): la franja sigue la capa estatal y no los puntos ASEA 2016 (hasta 357 m) | Apaseo el Alto 3.06 |
| 11 | 39.5-39.5 | 0.06 | interpolado_sin_fuente | no revisado de forma sistemática | Apaseo el Alto 0.06 |
| 12 | 39.5-45.3 | 5.75 | oficial_puntos_recta | no revisado de forma sistemática | Apaseo el Alto 5.75 |
| 13 | 45.3-47.6 | 2.56 | atlas_riesgos_estatal | no revisado de forma sistemática | Apaseo el Alto 2.55 |
| 14 | 47.6-47.9 | 0.28 | oficial_puntos_recta | no revisado de forma sistemática | Apaseo el Alto 0.28 |
| 15 | 47.9-52.1 | 4.58 | atlas_riesgos_estatal | no revisado de forma sistemática | Apaseo el Alto 0.35, Apaseo el Grande 4.23 |
| 16 | 52.1-57.4 | 5.44 | oficial_puntos_recta | no revisado de forma sistemática | Apaseo el Grande 5.44 |
| 17 | 57.4-59.9 | 2.55 | atlas_riesgos_estatal | no revisado de forma sistemática | Apaseo el Grande 2.55 |
| 18 | 59.9-61.0 | 1.23 | oficial_puntos_recta | no revisado de forma sistemática | Apaseo el Grande 1.23 |
| 19 | 61.0-62.4 | 1.48 | oficial_puntos_recta | no revisado de forma sistemática | Apaseo el Grande 1.48 |
| 20 | 62.4-63.4 | 1.01 | oficial_puntos_recta | no revisado de forma sistemática | Apaseo el Grande 1.01 |
| 21 | 63.4-73.0 | 9.81 | oficial_puntos_recta | franja no distinguible con claridad en las vistas revisadas ni en la recta ASEA ni en la capa estatal: la imagen no resuelve el conflicto de Celaya | Apaseo el Grande 0.50, Celaya 9.31 |
| 22 | 73.0-79.5 | 6.74 | oficial_puntos_recta | franja no distinguible con claridad en las vistas revisadas ni en la recta ASEA ni en la capa estatal: la imagen no resuelve el conflicto de Celaya | Celaya 6.74 |
| 23 | 79.5-84.6 | 5.05 | oficial_puntos_recta | no revisado de forma sistemática | Celaya 2.56, Santa Cruz de Juventino Rosas 2.49 |
| 24 | 84.6-90.1 | 5.47 | interpolado_sin_fuente | franja no distinguible con claridad en las vistas revisadas; sigue interpolado | Santa Cruz de Juventino Rosas 5.47 |
| 25 | 90.1-91.3 | 1.27 | oficial_puntos_recta | no revisado de forma sistemática | Santa Cruz de Juventino Rosas 1.27 |
| 26 | 91.3-93.0 | 1.58 | oficial_puntos_recta | no revisado de forma sistemática | Santa Cruz de Juventino Rosas 0.76, Villagrán 0.82 |
| 27 | 93.0-94.1 | 1.18 | oficial_puntos_recta | no revisado de forma sistemática | Villagrán 1.18 |
| 28 | 94.1-95.7 | 1.70 | oficial_puntos_recta | no revisado de forma sistemática | Santa Cruz de Juventino Rosas 1.17, Villagrán 0.53 |
| 29 | 95.7-106.9 | 11.38 | oficial_puntos_recta | no revisado de forma sistemática | Salamanca 4.33, Santa Cruz de Juventino Rosas 5.87, Villagrán 1.18 |
| 30 | 106.9-110.0 | 3.11 | oficial_puntos_recta | no revisado de forma sistemática | Salamanca 3.11 |
| 31 | 110.0-111.3 | 1.31 | oficial_puntos_recta | no revisado de forma sistemática | Salamanca 1.31 |
| 32 | 111.3-112.9 | 1.12 | oficial_puntos_recta | extremo final dentro de instalacion de medicion cercada junto a la central electrica (confirma el punto, no el recorrido) | Salamanca 1.12 |

Los municipios se calcularon con los límites de OpenStreetMap (no son los oficiales de INEGI).

## Puntos de control con documentos municipales

| Documento | Dato del documento | Capa 8 | Diferencia |
|---|---|---|---|
| Juventino Rosas, Actas 62 y 64 (2017) | 17,164.48 m en el municipio | 17.03 km | -0.8 % (incluye 5.47 km sin fuente) |
| Corregidora, Gaceta 19 (31-jul-2018) | 11,830.18 m en el municipio; comunidades Charco Blanco, La Cueva, Puerta de San Rafael y San Rafael | 10.85 km (incluye 4.56 km sin fuente) | -8 %; el trazo no entra a Charco Blanco ni a Puerta de San Rafael. La variante sur sí toca Charco Blanco |
| Villagrán, Acta 065 (30-jun-2017) | 3,359.75 m "al norte del Municipio" | 3.71 km (atlas: 4.45) | +10 % |
| Apaseo el Grande, Acta 51 (17-may-2017) | km 58+000 a 63+000 en el municipio | KP 58 y 63 caen en Apaseo el Grande | coincide (atlas a 62 m y 18 m) |

La coincidencia de longitudes no valida la posición. Las cifras municipales son de proyecto, no de obra terminada.

## Ejidos (`../ejidos/ejidos_ramal_capa8.csv`)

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
