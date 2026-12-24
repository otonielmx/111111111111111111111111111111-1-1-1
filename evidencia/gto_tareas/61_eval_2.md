# Tarea 61. Evaluador 2: G2 (principal) y G3 (segunda opinión)

No se editó el repositorio. Líneas según la versión en commit 67c96b3. EXP = DUCTOS_TC_ENERGY_expediente.md. Rutas cortas = dentro de /tmp/claude-0/s/835588926057/scratchpad/.

## G2

### 2. Salamanca, canales cruzados: 54 o 27. Veredicto: 27. Confianza alta en 27; el origen del duplicado no se pudo cotejar en imagen
- Chocan: EXP 1320 ("Salamanca 54") contra EXP 2123, IMPACTO_AMBIENTAL.md 176 y 180 (27).
- Fuente [OFICIAL, copia de texto del repo]: evidencia/municipios_gto/ambos_ASEA_1302-2016_modificacion.md, tabla de cruces del Ramal Salamanca, impresas pp. 31-34 de 44 (líneas 1498-1595). Recuento propio: 54 filas con municipio Salamanca, 27 claves distintas (R-306 a R-366), cada una dos veces con las mismas coordenadas; dos filas cambian solo el nombre (R-333 "CANAL" / "CANAL DE TIERRA"; R-345 "CANAL DE TIERRA" / "...SALAMANCA").
- Cita: "R-353 | CANAL DE TIERRA ARROYO FEO | ... | Salamanca". La tabla de IMPACTO lo cuenta como arroyo: 26 canales + 1 = 27.
- Límite: no hay PDF del 1302 en disco y su origen (104.209.210.233) está bloqueado. No se sabe si el duplicado está en el oficio o en la extracción.
- Hallazgo adicional en la misma línea: Celaya son 24 claves distintas con "canal", no 23 (líneas 1408-1444 de la copia; coincide con IMPACTO 174). Juventino Rosas 19 y San Luis de la Paz 12 + 27 arroyos cuadran.

Sustituir:
- EXP 1320. Actual: "[conteo automático del agente sobre el oficio 1302/2016; verificar]: Salamanca 54, Celaya 23, Juventino Rosas 19, San Luis de la Paz 12 más 27 arroyos."
  Nuevo: "[CÁLCULO: claves distintas en las tablas del oficio 1302/2016, sobre copia de texto; sin cotejar en imagen]: Salamanca 27 (26 canales y uno llamado «Canal de tierra Arroyo Feo»; en la copia cada clave aparece dos veces, de ahí el 54 anterior), Celaya 24, Juventino Rosas 19, San Luis de la Paz 12 más 27 arroyos."
- IMPACTO_AMBIENTAL.md 180. Actual: "es doble conteo (la tabla sale dos veces en la extracción); son 27 cruces únicos."
  Nuevo: "es doble conteo (las 27 claves R-306 a R-366 salen dos veces en la copia de texto; no se cotejó en imagen); son 27 cruces únicos: 26 canales y «Canal de tierra Arroyo Feo», contado arriba como arroyo."

### 13. Central de Salamanca: 757 / 878.83 / 927.10 MW y 119 / 137.95 MMPCD. Veredicto: todas correctas, miden cosas distintas. Confianza alta
| Cifra | Qué mide | Documento (cotejado en imagen) |
|---|---|---|
| 757 MW; 119 MMPCD; estación "hasta 245 MMPCD" | capacidad neta y consumo estimados en la evaluación social | [OFICIAL] CFE, EIS "347 CC Salamanca", sin fecha (anterior al 25-abr-2019, pues SENER 117.-DGISOS.372/2019 resuelve sobre 757 MW); gto35/49_dl/nexi/Sal_EIAreport2.pdf, PDF p. 10 (folio 9) |
| 878.83 MW netos (±10 %; bruta 896.67); 137.95 MMPCD al 100 % de carga | diseño autorizado en impacto ambiental | [OFICIAL] SEMARNAT, SGPA/DGIRA/DG/05382, 12-jul-2019; Sal_Certificate1.pdf pp. 5 y 8 |
| 927.1 MW | capacidad instalada de la central ya en operación comercial (14-feb-2025) | [OFICIAL] CFE, informe anual 2025 (BMV), p. 68 de 250, gto35/29_dl/bmv/infoanua_1553117_2025_1/; [OFICIAL] SENER, boletín 16-feb-2025 (reabierto hoy, 200; gto35/61_eval2_dl_sener/a.html) |

Citas: "757 MW capacidad neta a instalar ... se requerirán 119 MMPCD"; "878.83 MW ± 10% (capacidad bruta de 896.67 MW)"; "adicionando una capacidad instalada de 927.1 MW"; SENER: "El 14 de febrero de 2025, a las 00:00 horas, entró en operación comercial".
- 254 MMPCD (ASEA 1054/2016, p. 7, imagen: diseño de la estación del ramal hacia la termoeléctrica) y 245 MMPCD (EIS: capacidad de alimentación de la estación) son dos documentos distintos; ambos se leen así en imagen. No corregir ninguno.
- 14-feb-2025 está como [PRENSA] en EXP 988 y GUANAJUATO_INDICE 126 y como [OFICIAL] en EXP 1205 y siguientes: vale [OFICIAL: SENER]. El 1-mar-2025 (inauguración) es otro acto.
- El boletín de SENER dice además que la termoeléctrica quedó fuera de servicio al iniciar el ciclo combinado; toca EXP 1629 ("Presidencia y CFE difieren"). No prueba por qué ducto llega el gas.

Sustituir:
- EXP 2327. Actual: "137.95 MMPCD a plena carga." Nuevo: "137.95 MMPCD a plena carga, para 878.83 MW netos de diseño autorizado."
- EXP 2328. Actual: "suministro por el Ramal Salamanca, 119 MMPCD; estación de hasta 245 MMPCD." Nuevo: "suministro por el Ramal Salamanca, 119 MMPCD para 757 MW netos (estimación anterior a la autorización ambiental); estación de hasta 245 MMPCD. La capacidad instalada al operar es de 927.1 MW [OFICIAL: CFE, informe anual 2025, p. 68; SENER, 16-feb-2025]."
- EXP 988. Actual: "entró en operación el 14-feb-2025 [PRENSA]" Nuevo: "entró en operación comercial el 14-feb-2025 [OFICIAL: SENER, boletín del 16-feb-2025]"
- EXP 425. Actual: "(927.1 MW)." Nuevo: "(927.1 MW de capacidad instalada [OFICIAL: SENER; CFE]; el diseño autorizado en 2019 era de 878.83 MW y la evaluación social estimaba 757 MW)."
- EXP 1629. Actual: "(927.10 MW): inaugurado el 1-mar-2025." Nuevo: "(927.10 MW): operación comercial el 14-feb-2025 [OFICIAL: SENER]; inaugurado el 1-mar-2025."
- GUANAJUATO_INDICE.md 126. Actual: "construida 927.10 MW. Operación 14-feb-2025 [PRENSA]." Nuevo: "instalada 927.1 MW. Operación comercial 14-feb-2025 [OFICIAL: SENER]. Las tres potencias y los dos consumos son de documentos distintos (estimación social, diseño ambiental, central en operación)."
- GUANAJUATO_INDICE.md 188. Nuevo: "11. Resuelta: 757 MW / 119 MMPCD (evaluación social CFE), 878.83 MW / 137.95 MMPCD (SEMARNAT 05382), 927.1 MW (instalada, CFE y SENER)."

## G3

### 3. Apaseo el Alto, "ningún peso" / "sin ningún registro" / "No localizado". Veredicto: superadas; vale lo de Tareas 42 y 43. Confianza alta
- Chocan: EXP 588, 604, 622, 993 contra EXP 2262-2305.
- Cotejado en imagen [OFICIAL]: Acta CV, 23-mar-2018, p. 4 (actas_dl/alto/_15-18_105_CV_23_DE_MARZO_DE_2018.pdf): autoriza recibir "dos sillas de ruedas, cinco andaderas para adulto y una ambulancia". Factura de derechos 24-mar-2022 (gto35/42_dl/perm/1mzjVPG5OPj53OsmUc_c5EKUVna2LeAIa/, p. 2; lleva la leyenda "Documento Inválido: Para efectos fiscales"; trae RFC: no copiar): "TOTAL: 96,284.04".
- Cotejado en OCR: Acta CXXV (gto35/59A_dl/a125/a.pdf, PDF p. 92: "Gestión para la donación de una ambulancia ... TRANSCANADA ... $1,300,000.00"; p. 60: pintura para el CADI); Acta LXIII (59A_dl/a63, p. 15: "ocho votos a favor y dos votos en contra").
- "Ningún peso ... a ejidos" también choca con Tarea 58: 582/2019 documenta pagos a un ejido de Apaseo el Grande (contraprestación por servidumbre, no acción social). Cifras tomadas del expediente (Tarea 58), no reabiertas por mí.
- Un pago de derechos no es donativo. La entrega de lo donado no está localizada.

Sustituir:
- EXP 588. Actual: "**Ningún peso documentado de TGNH a municipios, DIF, ejidos o escuelas de Guanajuato.** Lo único con entrega reportada es en especie, sin valor y por una sola fuente de prensa."
  Nuevo: "**[CORREGIDO 24-dic-2026; este apartado es anterior a las tareas 42, 43 y 58]** Sí hay dinero documentado de la transportadora en Guanajuato, que no es donativo: derechos pagados a Apaseo el Alto por permisos y refrendos (p. ej. $96,284.04, 24-mar-2022) y contraprestación por servidumbre a un ejido de Apaseo el Grande (exp. 582/2019). En acción social no se localizó entrega de dinero a municipios. Lo donado en especie consta como anunciado, autorizado o recibido según el caso (ver tareas 43, 46 y boletín del 5-nov-2021)."
- EXP 604. Actual: "**Totales:** 0 pesos con monto localizado; 5 partidas sin monto. Sin ningún registro: San José Iturbide, San Diego de la Unión, Apaseo el Alto, Apaseo el Grande y Salamanca."
  Nuevo: "**Totales [CORREGIDO 24-dic-2026]:** las 5 partidas de esta tabla no traen monto. Fuera de ella constan: Apaseo el Alto, ambulancia, sillas y andaderas autorizadas (Acta CV, 23-mar-2018) y «gestión para la donación» de ambulancia por $1,300,000.00 (Acta CXXV), sin entrega localizada; Salamanca, anuncio de $1,800,000.00 para un centro comunitario (boletín 4-jun-2017, «invertirá»); gobierno estatal, camión recibido, $3,050,000.00 (boletín 5-nov-2021); San José Iturbide, referencias en actas a un donativo de asfalto sin monto (Acta 47 de 2019). No localizado en San Diego de la Unión ni Apaseo el Grande."
  (La parte de San José Iturbide depende del dictamen sobre la contradicción 11.)
- EXP 622. Actual: "| Guanajuato | 0 | Ninguno |". Nuevo: "| Guanajuato | sin entrega en dinero comprobada en acción social; montos anunciados o asentados: ver nota de 5 C | Ninguno comprobado con documento de gasto o alta |"
- EXP 993. Actual: "| Apaseo el Alto | No localizado | No localizado | No localizado | Sin libros localizados |"
  Nuevo: "| Apaseo el Alto | Uso de suelo, Acta LXIII (31-mar-2017, 8 a 2); licencias y refrendos 2018-2024 | Sí: p. ej. $96,284.04 (2022); ver tarea 42 | Autorizada recepción (Acta CV); gestión por $1,300,000.00 (Acta CXXV); entrega no localizada | Cuentas 2018-2019 sin donativo en efectivo identificado; inventario 4T-2019 con ambulancia de $1,159,000 sin decir que sea donada |"
- GUANAJUATO_INDICE.md 180: marcar "Resuelta: valen tareas 42, 43 y 58".

### 4. Expediente 755/2025: municipio. Veredicto: ambas correctas. Confianza alta
- La sentencia testa el municipio; la lista de acuerdos del mismo tribunal lo da como Apaseo el Alto.
- [OFICIAL] sentencia, gto35/58_dl/755-2025/755-2025.pdf, p. 1 (imagen): "MUNICIPIO: ********** ... ESTADO: GUANAJUATO", 30-ene-2026.
- [OFICIAL, informativo] lista "TRIBUNAL UNITARIO 53 / CELAYA", gto35/54_dl/tua/a_128_2025.html: "755/2025 ... APASEO EL ALTO ... SE ADMITE A TRAMITE LA DEMANDA 27/11/2025"; rows.csv: sentencia 30/01/2026. Las fechas coinciden con el resultando II de la sentencia (segundo dato). El 755/2025 de Manuel Doblado en la misma base es de otro órgano: no confundir.
- No se puede decidir el ejido: haría falta estrados del TUA 53 o la inscripción en el RAN.

Sustituir:
- EXP 1120. Actual: "**¿De qué ejido es? No se puede saber con este documento.**" Nuevo: "**¿De qué ejido es? No se puede saber con este documento.** El municipio tampoco consta en la sentencia, pero la lista de acuerdos del TUA 53 lo da como Apaseo el Alto [OFICIAL, informativo; tarea 54]."
- EXP 1036. Actual: "monto, ejido, municipio y titular testados." Nuevo: "monto, ejido, municipio y titular testados en la sentencia; la lista de acuerdos del TUA 53 da el municipio como Apaseo el Alto."
- EXP 1032. Actual: "[SIN VERIFICAR: versión pública subida por un tercero a Scribd; cotejar con el tribunal]" Nuevo: "[OFICIAL: versión pública del tribunal, https://doctransp.tribunalesagrarios.gob.mx/share/s/sSF2nTxORLqmVKXSVrFNcw; antes leída en copia de Scribd]". En EXP 1118 cambiar de igual modo "[SIN COTEJAR con el tribunal; ...]" (la copia oficial coincide en expediente y fecha; no hice cotejo palabra por palabra).
- EXP 378. Actual: "al parecer de Guanajuato; solo se vio un resumen en un sitio de terceros. [SIN VERIFICAR]" Nuevo: "Guanajuato (Apaseo el Alto según la lista de acuerdos); versión pública oficial leída (tarea 58). [OFICIAL]"
- GUANAJUATO_INDICE.md 181: "Resuelta: la sentencia testa el municipio; la lista de acuerdos da Apaseo el Alto."

### 12. Sitio vigente de Villagrán "pendiente". Veredicto: ya revisado; vale Tarea 48 y la sección 8. Confianza alta
- Chocan: PENDIENTES_ACCESO.md 94 contra 147 y gto35/48_villagran_sitio_nuevo.md.
- [OFICIAL] Reabierta hoy (200) https://municipiovillagran.gob.mx/transparencia/obligaciones-comunes/actas-de-sesiones/ (gto35/61_eval2_dl_vg/actas.html): pestañas "2024 2025" para Centralizada, JUMAPAV y DIF; 9 botones con enlace vacío.
- Matiz: EXP 2210 y BORRADORES línea 3 dicen "solo conserva 2024 y 2025", que sugiere que hay actas. No las hay en esa sección.

Sustituir:
- PENDIENTES_ACCESO.md 94. Actual: "**Sigue pendiente:** el sitio vigente municipiovillagran.gob.mx (las tareas 40 a 45 no reportan haber revisado ahí las actas) y las actas 81 a 118, con el municipio o el Archivo General del Estado."
  Nuevo: "**Sitio vigente municipiovillagran.gob.mx: ya revisado (tarea 48)**; la sección de actas no enlaza archivos y no hay menciones en lo descargado. **Siguen pendientes** las actas 81 a 118, con el municipio o el Archivo General del Estado."
- EXP 2210. Actual: "su sección de actas solo conserva 2024 y 2025 (visto por el autor el 23-dic-2026)." Nuevo: "su sección de actas muestra pestañas 2024 y 2025 sin archivos enlazados; dos actas (017 y 057) están como soporte del presupuesto (tarea 48)."
- BORRADORES_solicitud_actas_villagran.md 3. Actual: "(el sitio vigente solo conserva 2024 y 2025)" Nuevo: "(la sección de actas del sitio vigente no enlaza archivos)"

## Avisos
- La tabla de EXP 989-999 también parece atrasada en otras filas (Salamanca "No localizado" en donativos, frente al anuncio de 1.8 millones; Juventino Rosas, frente al camión reportado en EXP 1815). No está entre mis contradicciones; conviene revisarla.
- Datos personales: la factura de Apaseo el Alto trae RFC; el acta CV trae nombres en otros puntos. No se copiaron.
