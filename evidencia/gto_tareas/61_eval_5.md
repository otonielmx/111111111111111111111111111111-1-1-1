# Tarea 61, evaluador 5: G5 (8, 9, 11) y G1 (1, 6, 10)

EXP = /home/user/111111111111111111111111111111-1-1-1/DUCTOS_TC_ENERGY_expediente.md. Líneas tal como están hoy. S = /tmp/claude-0/s/835588926057/scratchpad. No edité el repositorio ni reabrí sitios: todo se leyó de disco.

## Resumen

| N.º | Veredicto | Confianza |
|---|---|---|
| 8 | El acto de donación publicado dice 217.22 m². Los 120 m² son el mínimo pedido antes (2017), repetido en 2018; no consta por qué | Alta |
| 9 | $3,050,000.00 (boletín estatal; "tres millones" es la misma cifra redondeada en el sumario) y 3.2 millones (empresa). No se puede decidir cuál es el valor de factura | Alta sobre lo que dice cada uno |
| 11 | Ambas son correctas y son cosas distintas: Acta 47 = pregunta de una regidora sobre asfalto "de Transcanada"; Acta 50 = asfalto donado por la secretaría estatal | Alta |
| 1 | 30-oct-2017 (Acta 64). El 17-oct-2017 solo se aprobó volver a tratarlo | Alta |
| 6 | 112.861 km de diseño autorizado ("112 km" es la misma cifra redondeada); las otras miden otra cosa o no son de fuente primaria. Longitud construida: no consta | Alta (diseño) |
| 10 | 3,359.75 m es la cifra del oficio municipal; "11" y "11 a 13 km" son de prensa y no se pueden explicar | Media |

## 8. El Divisador: 217.22 m² contra 120 m²

**Pasajes:** EXP l.1390, l.1417, l.1633; también l.1754-1755, l.1832-1833, l.2013; DIRECTORIO_PERSONAS.md l.201.

**Fuentes**
- [OFICIAL] Periódico Oficial 119, 2.a parte, 26-jul-2017, pp. 129-130 (imagen leída: S/puntos/05A_dl/po119/p-129.png y p-130.png): "cuenta con una superficie de 217.22 M2 (Doscientos diecisiete punto veintidós metros cuadrados)". Trae cuatro medidas: 10.00, 14.19, 16.66 y 26.71 m.
- [OFICIAL] Boletín estatal 4-jun-2017 (S/mun5/divisador/p_proyecta_inaeba_...txt): "con una extensión mínima de 120 metros cuadrados".
- [OFICIAL] Boletín estatal 4-oct-2018 (S/mun5/divisador/p_recibe_inaeba_...txt): "la donación de un terreno de 120 m2"; el alcalde: "Un terreno de 120 metros cuadrados que aprobó el Ayuntamiento".
- [CÁLCULO], suponiendo paralelos los lados Oriente y Poniente (el acuerdo no lo dice): (16.66 + 26.71) / 2 x 10.00 = 216.85 m². Concuerda con 217.22 y no con 120. Con el ancho deducido del lado Sur (10.02 m) da unos 217.2 (evidencia/puntos_a_revisar/05_A.md).

**Veredicto:** para la superficie donada por el Ayuntamiento vale 217.22 m². Los 120 m² son declaración (mínimo pedido y luego repetido). No se sabe qué dice la escritura; la cerraría la escritura de donación (ago-2018) o el inventario estatal de inmuebles.

**Texto a sustituir**
- l.1390: `- **Terreno de 120 m2** [OFICIAL, boletín estatal del 4-oct-2018, leído por mí]:` -> `- **Superficie que dice el boletín: 120 m2; el acuerdo publicado dice 217.22 m2** [OFICIAL; el acto de donación es el acuerdo, ver 5 unquinquagies] (boletín estatal del 4-oct-2018, leído por mí):`
- l.1417: `(1) el boletín estatal del 4-oct-2018 habla de un terreno de 120 m2, no de 217.22 m2;` -> `(1) la superficie donada según el acuerdo publicado es 217.22 m2 (cotejado en imagen); 120 m2 era el mínimo que pidió el instituto antes del acuerdo (boletín del 4-jun-2017) y lo repiten el boletín y el alcalde el 4-oct-2018, sin explicación;` y el encabezado `**Dos datos a cotejar, sin inferir:**` -> `**Dos datos, sin inferir:**`
- l.1633: `la diferencia con los 120 m² del boletín sigue sin explicación.` -> `vale 217.22 m² como superficie del acuerdo; los 120 m² del boletín de 2018 coinciden con el mínimo pedido en 2017 y no consta por qué se repiten. La escritura no se ha visto.`
- DIRECTORIO l.201: `y en el boletín sobre la donación de un terreno de 120 m2 (4-oct-2018)` -> `y en el boletín del 4-oct-2018, que da 120 m2 para ese terreno (el acuerdo publicado dice 217.22 m2)`
- l.1755, l.1833 y l.2013 ya son compatibles: sin cambio.
- Pendiente manual: la escritura de ago-2018 solo consta en Zona Franca (no consultar por agente).

## 9. Camión estatal de 2021

**Pasajes:** EXP l.1349, l.1418, l.1448; l.835 y l.2092 (3,050,000, sin cambio).

**Fuentes**
- [OFICIAL] Boletín estatal 5-nov-2021 (S/mun5/celaya_conf/boletin_2021-11-05.txt; texto, no hay PDF). Sumario: "un camión de ataque rápido a la SSPE, con un valor de tres millones de pesos". Cuerpo: "con un valor de 3 millones 050 mil pesos".
- [EMPRESA] TC Energía, nota del 8-nov-2021 (S/gto35/b27/tc/2021-11-08una-empresa-global-...txt; URL https://www.tcenergia.com/noticias/2021-11-08una-empresa-global-y-socialmente-responsable--coordinador-de-proteccion-civil-de-guanajuato/): "recibió de la Mtra. Pierce un vehículo de emergencia con valor de 3.2 millones de pesos donado por TC Energía al estado".

**Veredicto:** el 3.2 queda cotejado. "Tres millones" y 3,050,000 son el mismo boletín (cifra redonda y cifra detallada). Entre 3,050,000 y 3.2 millones NO SE PUEDE DECIDIR; ningún documento visto explica la diferencia. Lo cerraría la factura, el acta de entrega-recepción o el alta en el inventario de la secretaría estatal de seguridad.

**Texto a sustituir**
- l.1349: `El encabezado del mismo boletín dice "tres millones de pesos".` -> `El sumario del mismo boletín redondea a "tres millones de pesos". La empresa, en su nota del 8-nov-2021, da "3.2 millones de pesos" [EMPRESA]: https://www.tcenergia.com/noticias/2021-11-08una-empresa-global-y-socialmente-responsable--coordinador-de-proteccion-civil-de-guanajuato/`
- l.1418: `el boletín estatal dice $3,050,000.00; según el agente, la empresa dice 3.2 millones (sin cotejar por mí).` -> `el boletín estatal dice "3 millones 050 mil pesos" [OFICIAL] y la empresa "3.2 millones de pesos" (nota del 8-nov-2021) [EMPRESA]; ambas cotejadas en el texto. No se puede decidir cuál es el valor de factura.`
- l.1448: `la diferencia entre $3,050,000.00 y 3.2 millones sigue sin explicación.` -> `la diferencia entre $3,050,000.00 [OFICIAL] y 3.2 millones [EMPRESA] sigue sin explicación; la cerraría la factura, el acta de entrega o el alta en inventario.`

## 11. Asfalto de San José Iturbide

**Pasajes:** EXP l.1400 y l.1446; l.1903 y l.2029 (compatibles).

**Fuentes** (PDF en S/mun5/sji3/pdf/, páginas leídas en imagen)
- [OFICIAL] Acta 47, 22-ago-2019, p. 7: la regidora pide "información respecto al estatus de la donación de asfalto por parte de la Empresa Transcanada". El alcalde responde sobre la empresa que hay "un contrato de confidencialidad"; no confirma ni niega asfalto.
- [OFICIAL] Acta 50, 12-sep-2019, p. 11, tabla de obra: "APLICACIÓN DE ASFALTO (DONACIÓN POR SECRETARIA DE INFRAESTRUCTURA, CONECTIVIDAD Y MOBILIDAD DEL EDO. DE GTO.)", costo 122,286.45 (partida 6141, fondo 1100118 k086). La cifra es el costo de la obra de aplicación en el programa municipal, no el valor del asfalto donado.
- [OFICIAL] Acta 129, 27-ene-2021, p. 3: la misma obra con 12,228.63 dado de baja como remanente.

**Veredicto:** AMBAS, miden cosas distintas. El Acta 50 no habla de la empresa. Ningún documento dice que sea, o que no sea, el mismo asfalto por el que preguntó la regidora. Lo cerraría el convenio con la empresa o el recibo y alta del asfalto.

**Texto a sustituir**
- l.1446: `Según el agente, el asfalto del Acta 50 es una donación de la Secretaría de Infraestructura estatal, no de la empresa (sin cotejar por mí); la pregunta de la regidora en el Acta 47 sí atribuye el asfalto a la empresa.` -> `El Acta 50 (12-sep-2019, p. 11, cotejada en imagen) registra "aplicación de asfalto (donación por Secretaria de Infraestructura, Conectividad y Mobilidad del Edo. de Gto.)", con costo de obra de 122,286.45; no nombra a la empresa. Aparte, en el Acta 47 (p. 7) una regidora pregunta por una "donación de asfalto por parte de la Empresa Transcanada"; la respuesta del alcalde no la confirma. No consta que sea el mismo asfalto.`
- l.1400, añadir al final: ` La respuesta no confirma ni niega el asfalto. El asfalto del Acta 50 consta como donación de la secretaría estatal (ver 5 quaterquinquagies).`
- INVENTARIOS_DONACIONES.md l.21: `| San José Iturbide | Asfalto | 22-ago-2019, Acta 47 [OFICIAL, del expediente] |` -> `| San José Iturbide | Asfalto (pregunta de regidora; no confirmado. El del Acta 50 es donación estatal) | 22-ago-2019, Acta 47 [OFICIAL, del expediente] |`

## 1. Juventino Rosas: fecha del uso de suelo

**Pasajes:** EXP l.599 (errónea), l.996 (omite el Acta 64), l.412; l.978, l.981, l.1061-1065, l.1792 (correctas). lineas_de_tiempo/eventos.csv E0037 y sus copias en los tres LINEA_DE_TIEMPO_*.md (el hecho dice "aprobó" y la nota lo desmiente).

**Fuentes** [OFICIAL] (S/gto35/35_recuperado/acta63_jr y acta64_jr, imagen)
- Acta 63, 17-oct-2017, punto 8: "somete a aprobación del pleno del Ayuntamiento volver a tratar el análisis y/o aprobación del cambio de uso de suelo"; unanimidad.
- Acta 64, 30-oct-2017, punto 10: "se vuelve a tratar..."; "APROBÁNDOSE POR UNANIMIDAD de los ocho integrantes".

**Veredicto:** 30-oct-2017.

**Texto a sustituir**
- l.599: `el cambio de uso de suelo que quedó pendiente el 31-may-2017 (Acta 51) **se aprobó por unanimidad el 17-oct-2017 (Acta 63, punto 8)**. El punto no menciona donativo, convenio ni pago de derechos. Cierra el pendiente de la sección 5 terdecies.` -> `el cambio de uso de suelo que quedó pendiente el 31-may-2017 (Acta 51) se negó el 29-sep-2017 (Acta 62); el 17-oct-2017 (Acta 63, punto 8) solo se aprobó volver a tratarlo, y **se aprobó por unanimidad de ocho el 30-oct-2017 (Acta 64, punto 10)**. Los puntos de las actas 63 y 64 sobre el ducto no mencionan donativo ni pago de derechos. Cierra el pendiente de la sección 5 terdecies.` (Del Acta 64 leí el punto 10 sobre el ducto.) También en l.614 conviene añadir el enlace de ACTA64.pdf.
- l.996: `| Actas 51, 62 y 63 |` -> `| Actas 51, 62, 63 y 64 (aprobado el 30-oct-2017) |`
- l.412: `**No se halló la aprobación posterior** en las actas 52 a 56.` -> `La aprobación no está en las actas 52 a 56: llegó el 30-oct-2017 (Acta 64; ver 5 octovicies).`
- eventos.csv E0037, campo hecho: -> `El cabildo aprobó por unanimidad (Acta 63, punto 8) volver a tratar el cambio de uso de suelo que había negado el 29-sep-2017; la aprobación fue el 30-oct-2017 (Acta 64).`; cotejo -> `cotejado en imagen`; nota -> vacía. Regenerar las líneas de tiempo con generar.py.

## 6. Longitud del ramal a Salamanca

**Pasajes:** EXP l.26 (120 km), l.424 (112 / 116.88 / "unos 120 km (empresa)"), l.783 y l.2396 (112), l.1281 y l.1425 (112.861), l.1555 (~110); GUANAJUATO_INDICE.md l.124; eventos.csv E0040.

**Qué mide cada cifra**
- 112.861 km [OFICIAL]: longitud de diseño autorizada. ASEA/UGI/DGGTA/1054/2016, 30-sep-2016, p. 6 de 91 (imagen; S/mia/RESOLUTIVO_13HI2016G0024.pdf): "longitud de 112.861 km". La modificación 1302/2016 que hay en disco cambia el ducto principal (297+669 a 301+252) y no encontré cambio de longitud del ramal.
- 112 km [OFICIAL]: la misma, redondeada, en actas de Juventino Rosas (64, punto 10) y en la sentencia 755/2025 (p. 10, OCR: "un ramal de 24 pulgadas en 112 kilómetros").
- 116.88: cadenamiento en el título de un informe de prospección arqueológica de 2017, "Ramal a Salamanca km 0+000-116+880. Parte 1", que solo vi citado en la bibliografía del artículo de la revista Arqueología (S/mun5/apaseos/INAH_ceramica_Cuicillos_Cuates_Arqueologia65.md). Mide el tramo prospectado, no una longitud construida; el informe no se abrió.
- ~110 km [EMPRESA]: temporada abierta de 2017, "un ramal de aproximadamente 110 km" (S/gto35/49_dl/ta/tc.txt, l.29).
- 120 km [SECUNDARIA]: ficha de Global Energy Monitor. No hallé documento de la empresa con 120 km (búsqueda de texto en disco, no exhaustiva); la copia local de la ficha es una página de verificación y no se pudo releer. La empresa publica 316 km para norte y lateral juntos (informe anual 2025, S/gto35/38_dl/2025/ar.txt l.1863).

**Veredicto:** usar 112.861 km (diseño). La longitud realmente construida no consta; la cerraría el plano de obra terminada o el anexo técnico vigente del permiso.

**Texto a sustituir**
- l.26: `| **120 km** |` -> `| **112.861 km de diseño** [OFICIAL: ASEA 1054/2016]; Global Energy Monitor da 120 km [SECUNDARIA] |`
- l.424: `- Longitud del ramal: 112 km (acta), 116.88 km (informe del INAH), unos 120 km (empresa).` -> `- Longitud del ramal: 112.861 km de diseño autorizado [OFICIAL: ASEA 1054/2016, p. 6] ("112 km" en actas y sentencia). No son comparables: 116+880 es el cadenamiento de una prospección arqueológica de 2017; unos 110 km, la temporada abierta de la empresa [EMPRESA]; 120 km, Global Energy Monitor [SECUNDARIA]. La longitud construida no consta.`
- GUANAJUATO_INDICE l.124: `otras longitudes: 116.88 km (INAH), ~110 y ~120 km (empresa).` -> `otras cifras: 116+880 (cadenamiento de la prospección arqueológica citada del INAH), ~110 km (temporada abierta, empresa) y ~120 km (Global Energy Monitor, secundaria).`
- eventos.csv E0040, campo cifra: `120 km (112 km según acta; 116.88 km según informe del INAH)` -> `112.861 km de diseño (ASEA 1054/2016); 120 km según Global Energy Monitor`. Regenerar líneas de tiempo.

## 10. Villagrán: 3,359.75 m contra 11-13 km

**Pasajes:** EXP l.1359, l.1363, l.1728, l.1826, l.1172; GUANAJUATO_INDICE.md l.65.

**Fuentes**
- [OFICIAL] Acta 065, 30-jun-2017, punto 10.3, oficio PMV/DOP/DU/129-17 (imagen: S/puntos/01_A_acta65/p-08.png): "Con una Longitud de 3,359.75 metros según plano".
- [PRENSA] Reporte Bajío, 2-may-2018 (S/gto35/hem18/data/reporte.json): el alcalde "estimó" una franja "a lo largo de unos 11 kilómetros de terreno".
- [PRENSA, solo extracto, SIN VERIFICAR] El Sol del Bajío, 3-may-2018: "cerca de once a 13 kilómetros".
- [CÁLCULO ya en EXP l.1429, no rehecho] el trazo de puntos oficiales de 2016 unidos con recta da 3.71 km en Villagrán; es aproximado y no es un levantamiento.

**Veredicto:** la cifra documentada es 3,359.75 m (plano citado en el oficio de 2017). Las de prensa son estimación declarada; no consta si miden otro trazo o alcance. No afirmar que una sea error. Lo cerraría el plano anexo al oficio o el acta de aprobación de 2018.

**Texto a sustituir**
- l.1363: `- **A cotejar, sin inferir:** los 3,359.75 m no coinciden con los "11 a 13 km" que da la prensa para Villagrán.` -> `- **Longitud:** la cifra documentada es 3,359.75 m "según plano" [OFICIAL, Acta 065, cotejada en imagen]; el trazo de puntos de 2016 da 3.71 km [CÁLCULO, aproximado]. El alcalde estimó unos 11 km (Reporte Bajío, 2-may-2018) y El Sol del Bajío habla de 11 a 13 km (solo extracto) [PRENSA]; no consta qué miden esas cifras.`
- l.1728: `3,359.75 m (oficio de 2017) frente a unos 11 km;` -> `3,359.75 m (oficio de 2017, cifra documentada) frente a unos 11 km (estimación del alcalde en prensa);`
- GUANAJUATO_INDICE l.65: `La prensa habla de 11 a 13 km (no coincide).` -> `La prensa habla de unos 11 km y de 11 a 13 km; la cifra documentada en el Acta 065 es 3,359.75 m.`

## Observaciones fuera de las seis
- GUANAJUATO_INDICE.md l.178-187 lista estas contradicciones como abiertas; actualizar cuando se apliquen los cambios.
- La votación de Villagrán (7 a 2 en EXP l.600, l.611, l.997; 7 a 3 según Reporte Bajío) ya está señalada en l.1726; esos pasajes anteriores siguen dando 7 a 2 como dato único.

## No se pudo establecer
Superficie escriturada en El Divisador; valor de factura del vehículo; si el asfalto del Acta 47 y el del Acta 50 son el mismo; longitud construida del ramal; qué miden los 11-13 km.

## Hosts bloqueados
No abrí sitios. Durante búsquedas locales el proxy reportó rechazos (403) a transparenciacre.westcentralus.cloudapp.azure.com y movimientociudadano.mx, que no corresponden a consultas mías.

## Trabajo manual
Escritura de donación de El Divisador; factura o alta del vehículo; plano del oficio PMV/DOP/DU/129-17; convenio de San José Iturbide.
