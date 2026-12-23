# Capa de ejidos y comunidades del corredor Tula - Villa de Reyes y ramal Salamanca

Generada el 2026-12-23. 614 núcleos agrarios (608 ejidos, 6 comunidades).

## Fuente y fecha de corte
- Conjunto: Perimetrales de los núcleos agrarios certificados (RAN), republicado en el ArcGIS de SEMARNAT (no se bajó del RAN).
- URL: https://geomaticasig1.semarnat.gob.mx/arcgis/rest/services/apsDev/Temas_rio_Tula/MapServer/89
- Fecha de corte: la capa no la declara. Un servicio hermano del mismo servidor se titula "Perimetrales de los núcleos agrarios, 2024"
  (https://geomaticasig1.semarnat.gob.mx/arcgis/rest/services/Hosted/Perimetrales_de_los_n%C3%BAcleos_agrarios_224/FeatureServer); no se verificó que sean idénticos.
- El perimetral es referencia cartográfica, no un deslinde con valor legal.
- La capa no trae superficie ni fecha de certificación: la superficie es calculada (UTM 14N) y solo se conserva el programa.
- El municipio es el atributo de la capa; no se cruzó con límites del INEGI. La clave municipal de la capa a veces no coincide con el nombre.
- Geometría generalizada por el servidor a ~2 m (maxAllowableOffset 0.00002 grados), WGS84.

## Cobertura y cruce
| Estado | Municipio | Núcleos | Cruza | Cruce probable | <500 m | Sin cruce |
|---|---|---|---|---|---|---|
| Guanajuato | Apaseo el Alto | 26 | 0 | 5 | 0 | 21 |
| Guanajuato | Apaseo el Grande | 35 | 0 | 5 | 5 | 25 |
| Guanajuato | Celaya | 41 | 0 | 9 | 4 | 28 |
| Guanajuato | Salamanca | 55 | 0 | 4 | 1 | 50 |
| Guanajuato | San Diego de la Unión | 35 | 1 | 0 | 0 | 34 |
| Guanajuato | San José Iturbide | 3 | 3 | 0 | 0 | 0 |
| Guanajuato | San Luis de la Paz | 20 | 4 | 0 | 0 | 16 |
| Guanajuato | Santa Cruz de Juventino Rosas | 27 | 0 | 4 | 2 | 21 |
| Guanajuato | Villagrán | 12 | 0 | 4 | 1 | 7 |
| Estado de México | Jilotepec | 32 | 3 | 0 | 0 | 29 |
| Hidalgo | Huichapan | 35 | 1 | 0 | 1 | 33 |
| Hidalgo | Nopala de Villagrán | 9 | 3 | 0 | 2 | 4 |
| Hidalgo | Tula de Allende | 26 | 4 | 3 | 6 | 13 |
| Querétaro | Colón | 41 | 0 | 0 | 0 | 41 |
| Querétaro | Corregidora | 17 | 0 | 3 | 2 | 12 |
| Querétaro | El Marqués | 41 | 12 | 1 | 5 | 23 |
| Querétaro | Huimilpan | 15 | 0 | 3 | 3 | 9 |
| Querétaro | Pedro Escobedo | 18 | 5 | 0 | 2 | 11 |
| Querétaro | Querétaro | 41 | 6 | 0 | 1 | 34 |
| Querétaro | San Juan del Río | 52 | 11 | 0 | 3 | 38 |
| San Luis Potosí | Santa María del Río | 13 | 2 | 0 | 1 | 10 |
| San Luis Potosí | Villa de Reyes | 20 | 1 | 0 | 0 | 19 |

## Cómo leer el cruce
- "sí": lo toca un tramo con vértices PI oficiales o OpenStreetMap (OSM es colaborativo, no oficial).
- "probable": solo lo toca la unión recta entre puntos oficiales. Donde se pudo comparar (952 muestras a menos de 2 km de PI/OSM),
  la desviación mediana fue ~225 m y el 10 % superó 1.2 km. Todo el ramal Salamanca es de este tipo (no hay PI ni OSM del ramal en el archivo).
- "a menos de 500 m": no lo toca, pero con esa imprecisión podría cruzarlo (y algunos "probable" podrían no cruzar).
- Los metros son estimados: trazo compuesto de PI; donde falta, OSM; donde faltan ambos, recta. El CSV separa los metros por fuente.
- Trazo usado: ../ductos/ductos_TGNH.geojson (capas 1, 2 y 3; generado por otro proceso y no auditado aquí).

## Huecos
- Tierra Nueva (SLP): SIN datos. La consulta usó una clave municipal equivocada y se agotaron los créditos antes de repetirla.
- Variantes de escritura del municipio (con acento, p. ej. "VILLAGRÁN"): no verificadas. Los conteos pueden estar incompletos.
- Municipios fuera de la lista (p. ej. otros vecinos de Tula): no consultados en general.
- El trazo tiene huecos. En el ramal no hay línea en KP 14.3-16.4, 32.3-37.2, 45.3-47.6, 47.9-52.1, 57.3-59.8 y 84.6-90.1;
  el troncal también tiene interrupciones. Un "no" en esas zonas no descarta cruce.
- No se obtuvieron capas de tierras de uso común, zona parcelada ni asentamiento humano.

## Archivos
- ejidos_corredor_guanajuato.kml / .geojson
- ejidos_corredor_otros_estados.kml / .geojson
- ejidos_corredor.csv
- ejidos_base_todos.geojson (todo lo descargado, incluye municipios ajenos al corredor; entrada del script)
- cruce_ductos_ejidos.py: `python3 -I cruce_ductos_ejidos.py ejidos_base_todos.geojson <ductos.geojson>` (shapely>=2, pyproj).
  Sobrescribe los KML, GeoJSON y CSV.

## Importar en Google My Maps
1. Abrir https://www.google.com/mymaps y pulsar "Crear un mapa nuevo".
2. "Importar" en la primera capa y subir ejidos_corredor_guanajuato.kml.
3. "Añadir capa", "Importar" y subir ejidos_corredor_otros_estados.kml.
4. Para el trazo, añadir otra capa con los KML de ../ductos.
Colores: rojo = cruza; rojo anaranjado = probable; amarillo = <500 m; verde = ejido; morado = comunidad.
Si My Maps no respeta los estilos, agrupar por nombre: llevan el prefijo [CRUZA], [CRUCE PROBABLE] o [<500 m].

## Fuentes que no abrieron y pendientes
No abrieron (Firecrawl, 2026-12-23):
- https://datos.ran.gob.mx/conjuntoDatosPublico.php
- https://datos.ran.gob.mx/filescd/dgcat/ran_da_dgcat_poligonos_nucleos_agrarios_shp_gto.zip
- http://datos.ran.gob.mx/filescd/dgcat/ran_da_dgcat_poligonos_nucleos_agrarios_gto.kml
- https://www.datos.gob.mx/dataset/datos_geograficos_perimetrales_nucleos_agrarios_certificados_estado_formato_shape (404)
Acceso directo (curl/WebFetch) bloqueado por la red de la sesión: geomaticasig1.semarnat.gob.mx, datos.ran.gob.mx, inegi, conabio, services.arcgis.com.

Pendiente:
- Tierra Nueva: https://geomaticasig1.semarnat.gob.mx/arcgis/rest/services/apsDev/Temas_rio_Tula/MapServer/89/query?where=Clave_Esta%3D24+AND+Municipio+LIKE+%27%25TIERRA+NUEVA%25%27&outFields=*&returnGeometry=true&outSR=4326&f=json
- Variantes con acento: https://geomaticasig1.semarnat.gob.mx/arcgis/rest/services/apsDev/Temas_rio_Tula/MapServer/89/query?where=Clave_Esta%3D11+AND+%28Clave_Muni%3D44+OR+Municipio+LIKE+%27VILLAGR%25%27%29&outFields=*&returnGeometry=false&f=json
  (repetir para los demás municipios; la capa no admite paginación)
- Contraste con el original del RAN: https://datos.ran.gob.mx/filescd/dgcat/ran_da_dgcat_poligonos_nucleos_agrarios_shp_gto.zip (y _qro, _slp, _hgo, _mex).
  Ficha: https://www.historico.datos.gob.mx/busca/dataset/datos-geograficos-perimetrales-de-los-nucleos-agrarios-certificados-por-estado--formato-shape
- Límites municipales del INEGI (Marco Geoestadístico) para verificar la asignación municipal.

## Cruce v3 de Guanajuato (23-dic-2026)

`ejidos_gto_cruce_v3.csv`: los 354 polígonos de Guanajuato de la base, contra la capa 8 (v3) y la capa 9. Sin nombres de ejidatarios ni propietarios. Categoría (la primera que aplique): trazo oficial exacto PI 2; puntos de diseño con recta 30; interpolado 1; solo atlas estatal 3; solo OpenStreetMap 6; solo imagen 0; a menos de 500 m sin cruce 11; sin cruce 301. La columna `m_linea_atlas_completa_referencia` muestra 4 núcleos que solo toca la línea completa del atlas donde difiere de ASEA (no está en la capa). Las longitudes por fuente pueden traslaparse.

No se pudo contrastar contra el RAN: ran.gob.mx y www.ran.gob.mx cortan la conexión, y phina y datos.ran responden 403. **El cruce no sirve para afirmar que una parcela está afectada, ni para excavar.**
