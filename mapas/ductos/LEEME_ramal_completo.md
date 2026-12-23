# Ramal Salamanca: trazo continuo (capa 8)

Elaborado el 23-dic-2026. Archivos: `capas/8_ramal_salamanca_completo.kml` y `.geojson`.

**Advertencias.** No es un levantamiento ni un plano de obra terminada. No sirve para excavar, para linderos ni para afirmar que una parcela está o no afectada. Antes de excavar se pide localización en campo al operador. Las capas 1 a 7 no se modificaron.

## Resultado por clase de fuente

| Clase | km | Qué es |
|---|---|---|
| oficial_vertices | 0 | No hay vértices de diseño publicados del ramal |
| oficial_puntos_recta | 92.23 | Puntos ASEA (oficios 1054/2016 y 1302/2016, diseño 2016) unidos con recta, separados 2 km o menos |
| atlas_riesgos_estatal | 9.68 | Capa estatal de Guanajuato en ArcGIS Online (clase añadida: no estaba en la lista pedida). Está publicada junto a capas propias de un atlas de riesgos, pero sus metadatos no declaran institución |
| osm | 0 | OpenStreetMap no tiene el ramal |
| gem | 0 | No se usó en el trazo: demasiado grueso |
| plano_municipal | 0 | No se halló plano con geometría utilizable |
| imagen_satelital_interpretada | 0 | No se pudo ver imagen |
| interpolado_sin_fuente | 12.31 | Recta de relleno, sin fuente |
| **Total** | **114.21** | Longitud nominal 112.861 km: sobran 1.35 km (1.2 %) |

El exceso viene de unir puntos con ligeras desviaciones laterales y de los empalmes; no indica más ducto. Por cadenamiento (KP) la cobertura es: puntos ASEA 91.33, atlas 9.06, sin fuente 12.47 km.

De los 92.23 km de puntos ASEA: 35.60 km coinciden con el atlas estatal (300 m o menos), 25.34 km difieren de él (más de 300 m) y 31.29 km no tienen capa estatal con qué comparar (KP 0 a 39).

## Huecos sin fuente

| KP | km | Observación |
|---|---|---|
| 14.3-16.4 | 2.08 | Huimilpan. GEM se separa hasta 0.9 km; no se usó |
| 32.3-37.2 | 4.76 | Corregidora y límite con Apaseo el Alto. GEM se separa hasta 2.5 km. La recta probablemente está mal colocada (ver controles) |
| 84.6-90.1 | 5.47 | Juventino Rosas. El atlas pasa por aquí, pero en los extremos del hueco queda a 0.5-1.3 km de los puntos ASEA y no empalma; se dejó la recta. La línea del atlas está en `fuentes/` como alternativa |

Los huecos KP 45.3-47.6, 47.9-52.1 y 57.3-59.8 se cubrieron con el atlas estatal (empalmes a 124 m o menos de los puntos ASEA).

## Desacuerdos entre fuentes

El mayor es KP 63.4-73.0 (Celaya): el atlas se aparta hasta 2.8 km de los puntos ASEA. Se conservaron los puntos ASEA porque son densos y oficiales. No se sabe cuál corresponde a lo construido: el diseño es de 2016 y en mayo de 2017 se mencionaban modificaciones al proyecto (Acta 51 de Apaseo el Grande). En Cuicillos Cuates (km 65+601 a 65+701) una publicación del INAH dice que se propuso un desvío, sin constancia de que se ejecutara.

## Tramos

| # | KP | km | Clase | Contraste con atlas estatal | Municipios (km) |
|---|---|---|---|---|---|
| 1 | 0.0-14.3 | 14.76 | oficial_puntos_recta | sin capa del atlas en esta zona | Pedro Escobedo 10.93, Huimilpan 3.82 |
| 2 | 14.3-16.4 | 2.08 | interpolado_sin_fuente | sin fuente | Huimilpan 2.08 |
| 3 | 16.4-32.3 | 15.73 | oficial_puntos_recta | sin capa del atlas en esta zona | Huimilpan 9.44, Corregidora 6.29 |
| 4 | 32.3-37.2 | 4.76 | interpolado_sin_fuente | sin fuente | Corregidora 4.64, Apaseo el Alto 0.11 |
| 5 | 37.2-38.0 | 0.81 | oficial_puntos_recta | sin capa del atlas en esta zona | Apaseo el Alto 0.81 |
| 6 | 38.0-39.5 | 1.49 | oficial_puntos_recta | difiere (hasta 357 m) | Apaseo el Alto 1.49 |
| 7 | 39.5-45.3 | 5.75 | oficial_puntos_recta | concuerda | Apaseo el Alto 5.75 |
| 8 | 45.3-47.6 | 2.56 | atlas_riesgos_estatal | relleno de hueco | Apaseo el Alto 2.55 |
| 9 | 47.6-47.9 | 0.28 | oficial_puntos_recta | concuerda | Apaseo el Alto 0.28 |
| 10 | 47.9-52.1 | 4.58 | atlas_riesgos_estatal | relleno de hueco | Apaseo el Alto 0.35, Apaseo el Grande 4.23 |
| 11 | 52.1-57.4 | 5.44 | oficial_puntos_recta | concuerda | Apaseo el Grande 5.44 |
| 12 | 57.4-59.9 | 2.55 | atlas_riesgos_estatal | relleno de hueco | Apaseo el Grande 2.55 |
| 13 | 59.9-61.0 | 1.23 | oficial_puntos_recta | concuerda | Apaseo el Grande 1.23 |
| 14 | 61.0-62.4 | 1.48 | oficial_puntos_recta | difiere (hasta 473 m) | Apaseo el Grande 1.48 |
| 15 | 62.4-63.4 | 1.01 | oficial_puntos_recta | concuerda | Apaseo el Grande 1.01 |
| 16 | 63.4-73.0 | 9.81 | oficial_puntos_recta | difiere (hasta 2787 m) | Apaseo el Grande 0.50, Celaya 9.31 |
| 17 | 73.0-79.5 | 6.74 | oficial_puntos_recta | concuerda | Celaya 6.74 |
| 18 | 79.5-84.6 | 5.05 | oficial_puntos_recta | difiere (hasta 1290 m) | Celaya 2.56, Santa Cruz de Juventino Rosas 2.49 |
| 19 | 84.6-90.1 | 5.47 | interpolado_sin_fuente | sin fuente | Santa Cruz de Juventino Rosas 5.47 |
| 20 | 90.1-91.3 | 1.27 | oficial_puntos_recta | concuerda | Santa Cruz de Juventino Rosas 1.27 |
| 21 | 91.3-93.0 | 1.58 | oficial_puntos_recta | difiere (hasta 512 m) | Santa Cruz de Juventino Rosas 0.76, Villagrán 0.82 |
| 22 | 93.0-94.1 | 1.18 | oficial_puntos_recta | concuerda | Villagrán 1.18 |
| 23 | 94.1-95.7 | 1.70 | oficial_puntos_recta | difiere (hasta 442 m) | Villagrán 0.53, Santa Cruz de Juventino Rosas 1.17 |
| 24 | 95.7-106.9 | 11.38 | oficial_puntos_recta | concuerda | Santa Cruz de Juventino Rosas 5.87, Villagrán 1.18, Salamanca 4.33 |
| 25 | 106.9-110.0 | 3.11 | oficial_puntos_recta | difiere (hasta 440 m) | Salamanca 3.11 |
| 26 | 110.0-111.3 | 1.31 | oficial_puntos_recta | concuerda | Salamanca 1.31 |
| 27 | 111.3-112.9 | 1.12 | oficial_puntos_recta | difiere (hasta 785 m) | Salamanca 1.12 |

Los municipios se calcularon con los límites de OpenStreetMap (no son los oficiales de INEGI).

## Puntos de control con documentos municipales

| Documento | Dato del documento | Capa 8 | Diferencia |
|---|---|---|---|
| Juventino Rosas, Actas 62 y 64 (2017) | 17,164.48 m en el municipio | 17.03 km | -0.8 % (incluye 5.47 km sin fuente) |
| Corregidora, Gaceta 19 (31-jul-2018) | 11,830.18 m en el municipio; comunidades Charco Blanco, La Cueva, Puerta de San Rafael y San Rafael | 10.93 km | -7.6 %; el trazo no entra a Charco Blanco ni a Puerta de San Rafael (queda a 4 m y 222 m de esos polígonos ejidales) |
| Villagrán, Acta 065 (30-jun-2017) | 3,359.75 m "al norte del Municipio" | 3.71 km (atlas: 4.45) | +10 % |
| Apaseo el Grande, Acta 51 (17-may-2017) | km 58+000 a 63+000 en el municipio | KP 58 y 63 caen en Apaseo el Grande | coincide (atlas a 62 m y 18 m) |

La coincidencia de longitudes no valida la posición. Las cifras municipales son de proyecto, no de obra terminada.

## Ejidos (`../ejidos/ejidos_ramal_capa8.csv`)

Cruce geométrico del trazo contra los polígonos de `ejidos_base_todos.geojson` (mismo insumo que `cruce_ductos_ejidos.py`). Se hizo con un script aparte para separar metros por clase de fuente; no se reescribió `ejidos_corredor.csv`. La columna `estado_anterior` es la del corredor completo (incluye troncal). "Segunda fuente" del atlas significa que el atlas toca el mismo polígono, no que confirme la posición.

De los 37 ejidos "probable":

- **30 tienen cruce por puntos ASEA y una segunda fuente**: 28 en Guanajuato (atlas estatal) y La Cueva y San Rafael en Corregidora (gaceta).
- **7 siguen solo con puntos ASEA**: Tenería del Santuario, Valtierrilla, San Antonio de las Maravillas, La Pita, Apapátaro, Lagunillas y Vegil.

Además:

- La gaceta de Corregidora lista **Charco Blanco, Puerta de San Rafael, San Isidro y Loma de San Isidro**, que el trazo no toca: el cruce está documentado y la posición de la capa 8 ahí falla o es incompleta.
- **Ameche y San Cristóbal** (Apaseo el Grande) aparecen solo por el relleno del atlas (una sola fuente).
- **Magdalena de las Salinas, San José de Guanajuato, Santa Rita y San Salvador Torrecillas** solo los toca el atlas donde difiere de ASEA: sin resolver.
- **Franco** (Juventino Rosas) solo lo toca la recta sin fuente: no usar.

## Método

1. Puntos ASEA ya depurados de la capa 2, ordenados por KP.
2. Entre puntos separados 2 km o menos: recta (`oficial_puntos_recta`), contrastada con el atlas.
3. En huecos mayores: atlas estatal si empalma con los puntos (tres casos); si no, recta marcada `interpolado_sin_fuente`.
4. Longitudes geodésicas WGS84; distancias en UTM 14N. Se supone que las coordenadas ASEA son WGS84.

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
| CENAGAS, SENER, IPLANEG/SEIEG, Atlas Nacional de Riesgos | ver dominios bloqueados | No consultados directamente |
| datos.gob.mx | https://datos.gob.mx | El propio sitio responde 403; no se rodeó |
| Imagen satelital (Esri World Imagery, Sentinel-2/EOX) | server.arcgisonline.com, tiles.maps.eox.at | Bloqueadas; el intento vía Firecrawl no devolvió imagen. Sin interpretación |

**Dominios bloqueados por la red (para pedir permiso):** overpass-api.de, overpass.kumi.systems, overpass.private.coffee, api.openstreetmap.org, www.gem.wiki, globalenergymonitor.org, 104.209.210.233, www.cenagas.gob.mx, www.cre.gob.mx, geocomunes.org, server.arcgisonline.com, tiles.maps.eox.at, iplaneg.guanajuato.gob.mx, seieg.iplaneg.net, www.atlasnacionalderiesgos.gob.mx, y los servicios de arcgis.com por conexión directa (services*.arcgis.com).

## Licencias y atribución

- OpenStreetMap: © colaboradores de OpenStreetMap, ODbL 1.0 (límites municipales).
- Global Energy Monitor, datos de rastreadores: CC BY 4.0 (el texto de la wiki es CC BY-NC-SA).
- Atlas estatal de Guanajuato: **sin licencia declarada**. Confirmar permiso antes de redistribuir la capa 8 o `fuentes/`.
- Documentos ASEA, SEMARNAT y municipales: documentos públicos; citar el oficio.

## Para mejorar

1. Pedir a ASEA por transparencia los planos o coordenadas del cambio de uso de suelo forestal y las modificaciones del resolutivo para el ramal.
2. Pedir a Corregidora el archivo SHAPE y el croquis citados en la Gaceta 19/2018 (cubre el hueco KP 32-37).
3. Permitir los dominios de imagen satelital para revisar KP 32-37, 63-73 y 84-90.
