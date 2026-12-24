# Tarea 61-4: evaluación de G4 (principal) y G5 (segunda opinión)
Fecha UTC: 24-dic-2026. EXP = DUCTOS_TC_ENERGY_expediente.md. SP = scratchpad. No se editó el repositorio; no se leyeron otros 61_eval.

## Resumen
| N.º | Veredicto | Confianza |
|---|---|---|
| 5 CFE | 13.01 % (vigente), 15 % (inicial/máximo previsto), ~35 % de TGNH en 2055 y ~49 % del ducto nuevo miden cosas distintas. Queda un choque de calendario: CFE dijo "a partir de 2026", TC dice "en 2055" | Alta (cifras); media (calendario) |
| 7 Permiso | Vigente para Tula–Villa de Reyes: G/19897. G/19988 fue su permiso propio del 31-mar-2017 al 4-may-2018 (RES/956/2018) | Alta |
| 8 El Divisador | Lo donado por acuerdo: 217.22 m². Los 120 m² son el mínimo pedido en 2017, repetido en 2018 como lo aprobado | Alta (acuerdo); no se puede decidir por qué se repitió 120 |
| 9 Camión | $3,050,000 es la cifra oficial; "tres millones" es la misma, redondeada, en el mismo boletín; 3.2 millones es la cifra de la empresa. Cuál fue el valor facturado: no se puede decidir | Alta (quién dijo qué) |
| 11 Asfalto | Dos menciones distintas; no consta que sean el mismo asfalto | Alta |

---

## 5. Participación de CFE en TGNH (G4)
Pasajes: EXP l.51, l.182, l.244, l.1977, l.2382 (Tarea 57); también GUANAJUATO_INDICE.md l.137 y l.182; CONTRATADO_VS_CUMPLIDO.md l.59 (ya presenta ambas versiones).

Qué mide cada cifra:
- **13.01 %** [EMPRESA, informe anual 2025; SP/gto35/b24/rep/2025ar.txt]: participación adquirida en el 2T-2024, vigente al 31-dic-2025. "In second quarter 2024, the CFE became a partner in TGNH with a 13.01 per cent equity interest".
- **15 % y ~35 %** [EMPRESA, mismo informe, l.2335-2337 del texto]: "expected to increase to a maximum of 15 per cent, subject to regulatory approvals, and will increase to approximately 35 per cent upon expiry of the contract in 2055". También MD&A 3T-2022 (SP/gto35/28_dl/tc/md2022.pdf, p.48).
- **~49 %** [EMPRESA, anuncio 4-ago-2022; SP/gto35/28_dl/ann.html]: no es participación en TGNH: "reflecting the equivalent of approximately 49 per cent of the net value of the Southeast Gateway Pipeline and 15 per cent of the other TGNH pipelines".
- **"15 por ciento y, a partir del año 2026, ... hasta 49 por ciento"** [OFICIAL, evento relevante CFE, 7-jul-2022; SP/gto35/57_dl/cnbv/ev1204139/eventemi_1204139_1.json]. El texto no dice sobre qué entidad o ducto es el 49 %. El boletín CFE de 1-jul-2022, según evidencia/gto_tareas/28_cfe_2019_2022.md l.65, dice "15% en toda la sociedad" y hasta 49 % en el ducto de extensión; NO lo reabrí (curl a cfe.gob.mx falló por cadena de certificado; no se desactivó la verificación).

Por tanto l.244 atribuye al evento relevante algo que no dice ("equivalente en el ducto nuevo") y l.2382 dice "Concuerda" cuando las fechas (2026 / 2055) no concuerdan.

Sustituciones:
1. l.51. Actual: "- La CFE puede tener participación accionaria en TGNH. CFE anunció 15 % inicial y "hasta 49 por ciento" desde 2026 (evento relevante, 7-jul-2022); TC Energy precisó cerca de 35 % de TGNH en 2055, equivalente a cerca de 49 % del ducto nuevo y 15 % de los demás (4-ago-2022). Hoy: 13.01 %."
   Nuevo: "- La CFE tiene 13.01 % de TGNH desde el 2T-2024 [EMPRESA: informe anual 2025]. En 2022 la CFE anunció 15 % inicial y "hasta 49 por ciento" a partir de 2026 (evento relevante, 7-jul-2022); TC Energy publicó 15 % y cerca de 35 % de TGNH al vencer el contrato en 2055, equivalente a cerca de 49 % del valor neto de Puerta al Sureste y 15 % de los demás ductos (4-ago-2022). Las fechas de las dos versiones (2026 y 2055) no coinciden."
2. l.182. Actual: "Máximo 15 % y cerca de 35 % en 2055" -> Nuevo: "Previsto: hasta un máximo de 15 % (sujeto a autorizaciones) y cerca de 35 % al vencer el contrato en 2055"
3. l.244. Actual: "El "35 %" es la proyección a 2055 y el "49 %" (dicho por Bartlett y en el evento relevante de CFE del 7-jul-2022) es el equivalente en el ducto nuevo."
   Nuevo: "El "35 %" es la proyección de TC Energy para TGNH en 2055; según la empresa equivale a cerca de 49 % del valor neto de Puerta al Sureste y 15 % de los demás ductos (4-ago-2022). La CFE anunció "hasta 49 por ciento" a partir de 2026 (evento relevante, 7-jul-2022, que no precisa sobre qué activo); esa fecha no coincide con la de la empresa."
4. l.1977. Actual: "- **Alianza de 2022:** CFE con 15 % y hasta cerca de 35 % en 2055," -> Nuevo: "- **Alianza de 2022:** CFE con 15 % previsto (13.01 % efectivo desde el 2T-2024) y hasta cerca de 35 % en 2055,"
5. l.2382. Actual: "**Concuerda con TC Energy (4-ago-2022): cerca de 35 % de TGNH al vencer el contrato en 2055, equivalente a cerca de 49 % del valor neto de Puerta al Sureste y 15 % de los demás ductos.**"
   Nuevo: "**TC Energy (4-ago-2022) publicó cerca de 35 % de TGNH al vencer el contrato en 2055, equivalente a cerca de 49 % del valor neto de Puerta al Sureste y 15 % de los demás ductos. La cifra de 49 % aparece en ambas, pero el evento relevante no dice sobre qué activo y la fecha difiere (CFE: a partir de 2026; TC Energy: 2055). Hoy: 13.01 %.**"
6. GUANAJUATO_INDICE l.137: al final de "... desde 2026." añadir " TC Energy dice 15 % y cerca de 35 % al vencer el contrato en 2055."

## 7. Permiso G/19988 contra G/19897 (G4)
Pasajes: EXP l.116, l.239, l.354-356, l.782, l.1553, l.1615; FIRMAS l.169; lineas_de_tiempo general l.317 y por_estado l.89, 229, 592, 808, 975, 1297; mapas/VERIFICACION_mapas.md l.47 y 56; mapas/ductos/LEEME_ramal_completo.md l.151; GUANAJUATO_INDICE l.184.

Fuente decisiva [OFICIAL]: RES/232/2022 de la CRE, versión pública, resultandos 18.º a 22.º (SP/subsidiarias/cne/RES232_texto.md l.98-118; pp. 4-5 según el paginado del texto):
> "VIGÉSIMO SEGUNDO. Que el 4 de mayo de 2018, mediante la resolución número RES/956/2018, la Comisión aprobó la terminación anticipada del permiso de transporte de gas natural número G/19988/TRA/2017 y a su vez aprobó la modificación del permiso de transporte de gas natural número G/19897/TRA/2017, otorgado a TGNH, con la finalidad de integrar la infraestructura del permiso número G/19988/TRA/2017."
La solicitud es del 14-ago-2017 (resultando 20.º). Límites: no tengo el texto de la RES/956/2018; leí la RES/232 solo como texto extraído (el PDF no está en disco, no pude cotejar imagen). Su nota al pie 4 escribe "G/19888" (errata frente al cuerpo).
**Aviso de acceso:** el proxy devolvió hoy 403 al host de ese PDF (transparenciacre.westcentralus.cloudapp.azure.com). El informe evidencia/guanajuato/subsidiarias_informe.md dice que se leyó "vía Firecrawl", contrario a la regla vigente sobre hosts bloqueados. No lo reabrí. El coordinador debe decidir si conserva esa fuente.

Compatibles con ello: tabla SENER abr-2018 (evidencia/sener, anterior al 4-may-2018) lista Tula–VdR con G/19988 y Tuxpan–Tula con G/19897 [OFICIAL]; el título público G/19988 (SP/salamanca/txt/permiso_19988.txt) es el original de 2017; la lista DOF de 22-feb-2019 ya va bajo G/19897 (dof.gob.mx/nota_detalle.php?codigo=5550975, abierta hoy). La Gaceta de Corregidora 19 (31-jul-2018) cita el título G/19988 entre los documentos exhibidos; no establecí la fecha en que se presentaron.
La integración de G/160 (Naranjos–El Sauz) es otro asunto y sigue como dice l.356.

Sustituciones:
1. l.354. Actual: "- En 2018, **Tula–Villa de Reyes tenía el permiso G/19988/TRA/2017** (otorgado el 31-mar-2017, 30 años) y **Tuxpan–Tula el G/19897/TRA/2017**."
   Nuevo: "- **Tula–Villa de Reyes tuvo el permiso propio G/19988/TRA/2017** (otorgado el 31-mar-2017, 30 años) hasta el 4-may-2018, cuando la CRE (RES/956/2018) aprobó su terminación anticipada e integró esa infraestructura en el **G/19897/TRA/2017**, que era el de Tuxpan–Tula [OFICIAL: RES/232/2022, resultando 22.º]. La tabla de la SENER de abril de 2018 es anterior a ese cambio."
2. l.355. Actual: "- En 2025 el DOF publica las tarifas de los seis tramos, incluido Tula–Villa de Reyes, bajo el G/19897. Corrige la sección 5 quater, donde dije que un solo permiso cubría todo sin matizar la fecha."
   Nuevo: "- Desde 2019 las tarifas de Tula–Villa de Reyes se publican bajo el G/19897; en 2025 el DOF publica seis tramos bajo ese número."
3. l.356, dos cambios. Actual: "ni ninguna que integre o extinga los permisos G/160 y G/19988; dos búsquedas no la devolvieron." -> Nuevo: "ni ninguna que integre o extinga el permiso G/160; dos búsquedas no la devolvieron (el G/19988 quedó integrado en el G/19897 por la RES/956/2018, 4-may-2018)." Actual: "No sé si los permisos se fusionaron o si solo se unificaron las tarifas." -> Nuevo: "No sé si el G/160 se fusionó o si solo se unificaron sus tarifas."
4. l.116. Actual: "TGNH es titular del permiso **G/19897/TRA/2017**." -> Nuevo: "TGNH es titular del permiso **G/19897/TRA/2017**, que desde el 4-may-2018 (RES/956/2018) incluye Tula–Villa de Reyes, antes con permiso propio (G/19988/TRA/2017)."
5. l.782. Actual: "Confirma el permiso propio de Tula–Villa de Reyes (sección 5 duodecies)." -> Nuevo: "Es el permiso propio original de Tula–Villa de Reyes; la CRE aprobó su terminación anticipada el 4-may-2018 y lo integró en el G/19897 (sección 5 duodecies)."
6. l.1615. Actual: "- **Duda de permiso:** un PDF público nombra el permiso de este ducto como G/19988/TRA/2017, mientras las listas de tarifas van bajo el G/19897/TRA/2017 (ver sección sobre la integración de permisos)."
   Nuevo: "- **Permiso (duda resuelta):** el PDF público G/19988/TRA/2017 es el título original de 2017; la CRE lo dio por terminado el 4-may-2018 (RES/956/2018) e integró el ducto en el G/19897/TRA/2017, bajo el que van las tarifas [OFICIAL: RES/232/2022]."
7. mapas/VERIFICACION_mapas.md l.56. Actual: "Permiso: Tula-Villa de Reyes es G/19988/TRA/2017; G/19897/TRA/2017 corresponde a Tuxpan-Tula según el expediente del repositorio." -> Nuevo: "Permiso: Tula-Villa de Reyes tuvo el G/19988/TRA/2017 (2017); desde el 4-may-2018 (RES/956/2018) está integrado en el G/19897/TRA/2017, junto con Tuxpan-Tula."
8. mapas l.47 y LEEME_ramal_completo l.151: "permiso G/19988/TRA/2017" -> "título original G/19988/TRA/2017 (terminado en 2018)".
9. Líneas de tiempo (general l.317 y las 6 copias de por_estado). Actual: "No consta resolución de integración (ver §5 duodecies)." -> Nuevo: "La RES/956/2018 (4-may-2018) terminó el G/19988 e integró Tula–Villa de Reyes en el G/19897 (RES/232/2022)." Conviene añadir fila 4-may-2018 con ese hecho.
10. GUANAJUATO_INDICE l.184: "(EXP líneas 354-356 y 1615; duda ya anotada)" -> "resuelta: G/19988 terminado el 4-may-2018 (RES/956/2018) e integrado en G/19897".
FIRMAS l.169 es correcta como hecho de 2017.

## 8. El Divisador: 217.22 m² contra 120 m² (G5)
Pasajes: EXP l.1390, l.1417, l.1633, l.1755, l.1833, l.2013; INDICE l.87 y 185; líneas de tiempo general l.337/466, por_estado l.243/318, por_municipio l.208.
- [OFICIAL] PO 119, 2.ª parte, 26-jul-2017, pp. 129-130 (SP/puntos/05A_dl/po119/p-129.png, visto en imagen): "superficie de 217.22 M2 (Doscientos diecisiete punto veintidós metros cuadrados)".
- [OFICIAL] Boletín 4-jun-2017 (SP/mun5/sal3/txt/boletin_2017-06-04_66383.txt): "con una extensión mínima de 120 metros cuadrados".
- [OFICIAL] Boletín 4-oct-2018 (misma carpeta, boletin_2018-10-04_118323.txt): el alcalde: "Un terreno de 120 metros cuadrados que aprobó el Ayuntamiento".
Veredicto: la superficie donada según el acto publicado es 217.22 m². 120 m² es un requisito mínimo (2017) y lo que boletín y alcalde dijeron en 2018; esta última frase no coincide con el acuerdo. Qué dice la escritura: no se puede decidir (la cerraría la escritura o el folio del Registro Público).

Sustituciones:
1. l.1390. Actual: "- **Terreno de 120 m2** [OFICIAL, boletín estatal del 4-oct-2018, leído por mí]:" -> Nuevo: "- **Terreno: el boletín dice 120 m2; el acuerdo publicado dice 217.22 m2 (PO 119, 2017), que es la superficie donada según el acto** [OFICIAL, boletín estatal del 4-oct-2018, leído por mí]:"
2. l.1417. Actual: "(1) el boletín estatal del 4-oct-2018 habla de un terreno de 120 m2, no de 217.22 m2;" -> Nuevo: "(1) el boletín estatal del 4-oct-2018 habla de 120 m2; el acuerdo publicado dona 217.22 m2 y 120 m2 era el mínimo que pidió el instituto en 2017 (boletín del 4-jun-2017). No se ha visto la escritura;"
3. l.1633. Actual: "la diferencia con los 120 m² del boletín sigue sin explicación." -> Nuevo: "la superficie del acto publicado es 217.22 m²; los 120 m² eran el mínimo pedido en 2017. No consta por qué se repitió 120 en 2018."
4. l.1755. Actual: "- **La diferencia de superficie sigue sin explicación:**" -> Nuevo: "- **Superficie del acuerdo: 217.22 m². No consta por qué en 2018 se dijo 120:**"
5. Líneas de tiempo, fila 4-oct-2018 (las tres). Actual: "la diferencia sigue sin explicación." -> Nuevo: "120 m² era el mínimo pedido por el instituto en 2017; no consta por qué se repitió como superficie aprobada." Y en la columna de superficie "120 m²" -> "120 m² (según boletín)".
6. INDICE l.185: -> "8. El Divisador: resuelta en cuanto al acto (217.22 m²; 120 m² = mínimo pedido y cifra del boletín de 2018); falta la escritura."

## 9. Camión estatal de 2021 (G5)
Pasajes: EXP l.835, l.1192, l.1349, l.1418, l.1448; INDICE l.144 y 186; TRATADOS l.29; DIRECTORIO l.198; FIRMAS l.229.
- [OFICIAL] Boletín 5-nov-2021 (SP/mun5/celaya_conf/boletin_2021-11-05.txt): entradilla "con un valor de tres millones de pesos"; cuerpo "con un valor de 3 millones 050 mil pesos".
- [EMPRESA] tcenergia.com, nota del 8-nov-2021, abierta hoy (SP/gto35/e4_tc/camion.html): "un vehículo de emergencia con valor de 3.2 millones de pesos donado por TC Energía al estado". https://www.tcenergia.com/noticias/2021-11-08una-empresa-global-y-socialmente-responsable--coordinador-de-proteccion-civil-de-guanajuato/
Veredicto: usar 3,050,000 como cifra oficial y 3.2 millones como cifra de la empresa. 3.05 no se redondea a 3.2: son dos declaraciones distintas. Lo cerraría la factura, el contrato de donación o el alta en inventario de la Secretaría de Seguridad.
Sustituciones:
1. l.1418. Actual: "- **Camión donado en 2021:** el boletín estatal dice $3,050,000.00; según el agente, la empresa dice 3.2 millones (sin cotejar por mí)."
   Nuevo: "- **Camión donado en 2021:** el boletín estatal dice 3 millones 050 mil pesos [OFICIAL] (su entradilla redondea a \"tres millones\"); la empresa dice 3.2 millones [EMPRESA, nota del 8-nov-2021, leída]. Sin factura ni alta en inventario."
2. l.1448. Actual: "la diferencia entre $3,050,000.00 y 3.2 millones sigue sin explicación." -> Nuevo: "3,050,000 pesos es la cifra del boletín oficial y 3.2 millones la de la empresa; no consta el valor facturado."
3. INDICE l.186: -> "9. Camión estatal: 3,050,000 pesos [OFICIAL] y 3.2 millones [EMPRESA]; \"tres millones\" es redondeo del boletín. Falta factura."

## 11. Asfalto de San José Iturbide (G5)
Pasajes: EXP l.1400, l.1446, l.1903, l.2029; líneas de tiempo general l.569, por_estado l.364, por_municipio l.302; INDICE l.188.
Cotejado hoy en imagen:
- [OFICIAL] Acta 47, 22-ago-2019, p.7 (SP/mun5/sji3/pdf/2022_04_ACTA-NO.-47-ORD.pdf): la regidora pide "información respecto al estatus de la donación de asfalto por parte de la Empresa Transcanada"; el alcalde responde sobre la empresa que hay "un contrato de confidencialidad". La respuesta no confirma ni niega que la donación sea de asfalto.
- [OFICIAL] Acta 50, 12-sep-2019, p.11 (mismo directorio, ...-50-ORD.pdf): "APLICACIÓN DE ASFALTO (DONACIÓN POR SECRETARIA DE INFRAESTRUCTURA, CONECTIVIDAD Y MOBILIDAD DEL EDO. DE GTO.)", partida 6141, fondo 1100118 k086, 122,286.45 (costo de la obra o acción, no valor declarado del asfalto).
Veredicto: ambas son correctas y son registros distintos: una pregunta que atribuye una donación de asfalto a la empresa y una partida de aplicación de asfalto donado por el Estado. No consta que sea el mismo asfalto ni que no lo sea. Lo cerraría el convenio con la empresa o el acta de entrega del asfalto.
Sustituciones:
1. l.1446. Actual: "Según el agente, el asfalto del Acta 50 es una donación de la Secretaría de Infraestructura estatal, no de la empresa (sin cotejar por mí); la pregunta de la regidora en el Acta 47 sí atribuye el asfalto a la empresa."
   Nuevo: "El Acta 50 (12-sep-2019, p. 11; cotejada en imagen) registra \"aplicación de asfalto\" donado por la Secretaría de Infraestructura del Estado (122,286.45 de costo de la obra o acción); el Acta 47 recoge la pregunta de una regidora sobre una donación de asfalto de la empresa. No consta que sean el mismo asfalto."
2. Líneas de tiempo (3 copias). Actual: "*Nota: El agente dice que el asfalto del Acta 50 es donación de la Secretaría de Infraestructura estatal (sin cotejar); la regidora en Acta 47 sí lo atribuye a la empresa. Texto del contrato no localizado.*"
   Nuevo: "*Nota: El Acta 50 (p. 11) registra asfalto donado por la Secretaría de Infraestructura estatal; no consta que sea el asfalto por el que preguntó la regidora. Texto del contrato no localizado.*"
3. INDICE l.188: -> "12. San José Iturbide: resuelta: el acta 47 (pregunta sobre asfalto de la empresa) y el acta 50 (asfalto donado por el Estado) son registros distintos; no consta que sea el mismo."

## Para el coordinador
- La fuente del punto 7 (RES/232/2022) se obtuvo antes vía Firecrawl de un host que hoy el proxy rechaza con 403 (ver punto 7).
- Las líneas citadas son las actuales al hacer esta revisión. No se copiaron nombres de particulares, CURP ni RFC.
