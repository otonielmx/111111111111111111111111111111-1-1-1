# Tarea 61-1. Evaluador 1: grupos G1 (contradicciones 1, 6, 10) y G2 (2, 13)

EXP = DUCTOS_TC_ENERGY_expediente.md. SP = /tmp/claude-0/s/835588926057/scratchpad. No edité el repositorio ni abrí sitios nuevos. Los números de línea son de la versión leída hoy.

| n | Veredicto corto | Confianza |
|---|---|---|
| 1 | 30-oct-2017 es la aprobación; 17-oct solo reabre | alta |
| 6 | Miden cosas distintas: 112.861 autorizado; 116.88 cadenamiento de prospección; 120 sale de la cifra de 2023; 110 de 2024-2025 | alta (la derivación del 120: media) |
| 10 | 3,359.75 m es la cifra oficial; 11 a 13 km es prensa sin respaldo documental; la causa de la diferencia no se puede decidir | alta / no decidible |
| 2 | 27 cruces en Salamanca, no 54; además Celaya son 24, no 23 | alta |
| 13 | Miden cosas distintas (estudio social, autorización ambiental, central construida) | alta (958.18: media) |

---

## 1. Juventino Rosas: fecha de aprobación del uso de suelo

**Veredicto:** correcta 30-oct-2017 (Acta 64, punto 10). El 17-oct-2017 (Acta 63, punto 8) solo se aprobó volver a tratar el asunto. **Confianza alta.**

**Fuentes [OFICIAL], leídas en texto e imagen:**
- SP/gto35/35_recuperado/acta63_jr/ACTA63.pdf, p. 5 del PDF: "somete a aprobación del pleno del Ayuntamiento volver a tratar el análisis y/o aprobación del cambio de uso de suelo".
- SP/gto35/35_recuperado/acta64_jr/ACTA64.pdf, pp. 11-12 del PDF: "se vuelve a tratar el análisis y/o aprobación"; "APROBÁNDOSE POR UNANIMIDAD de los ocho integrantes del Ayuntamiento presentes".

**Pasajes que chocan:** EXP l.599 (mal); EXP l.978, l.981, l.1061-1065 (bien); lineas_de_tiempo (nota de E0036 y texto de E0037).

**Sustituciones:**

EXP l.599
- Actual: `**se aprobó por unanimidad el 17-oct-2017 (Acta 63, punto 8)**. El punto no menciona donativo, convenio ni pago de derechos. Cierra el pendiente de la sección 5 terdecies.`
- Nuevo: `el 29-sep-2017 se negó por unanimidad (Acta 62); el 17-oct-2017 solo se aprobó volver a tratarlo (Acta 63, punto 8) y **se aprobó por unanimidad de los ocho presentes el 30-oct-2017 (Acta 64, punto 10)**. El punto 10 no menciona donativo ni pago de derechos; sí deja once convenios pendientes, con plazo de seis meses. Cierra el pendiente de la sección 5 terdecies (ver sección 5 octovicies).`

lineas_de_tiempo/eventos.csv (después, regenerar con generar.py)
- E0036, nota. Actual: `No se halló la aprobación en las actas 52 a 56; se aprobó el 17-oct-2017 (Acta 63).` Nuevo: `No se halló la aprobación en las actas 52 a 56; se negó el 29-sep-2017 (Acta 62) y se aprobó el 30-oct-2017 (Acta 64).`
- E0037, hecho. Actual: `El cabildo aprobó por unanimidad (Acta 63, punto 8) el cambio de uso de suelo que había quedado pendiente; el punto no menciona donativo, convenio ni pago de derechos.` Nuevo: `El cabildo aprobó por unanimidad (Acta 63, punto 8) volver a tratar el cambio de uso de suelo; no es la aprobación.`
- E0037, nota. Actual: `CORRECCIÓN: el 17-oct-2017 solo se aprobó VOLVER A TRATAR el asunto; no es la aprobación del cambio de uso de suelo (que fue el 30-oct-2017, Acta 64).` Nuevo: `La aprobación fue el 30-oct-2017 (Acta 64).`

---

## 6. Longitud del ramal a Salamanca

**Veredicto:** no hay una sola cifra; miden cosas distintas.

| Cifra | Qué mide | Fuente |
|---|---|---|
| 112.861 km | Longitud de diseño autorizada en impacto ambiental. La modificación 1302/2016 cambió el ducto principal, no el ramal | [OFICIAL] ASEA/UGI/DGGTA/1054/2016, p. 6 de 91 (SP/mia/RESOLUTIVO_13HI2016G0024.pdf, imagen): "longitud de 112.861 km" |
| 112 km | La misma cifra sin decimales, al describir el proyecto | [OFICIAL] Acta 64 de Juventino Rosas, punto 10, p. 11 PDF (imagen); sentencia 755/2025, p. 10 (OCR, vía SP/gto35/58_sentencias_agrarias.md; no releí la imagen) |
| 116.88 km | Cadenamiento "km 0+000-116+880" del título de un informe preliminar de prospección arqueológica de 2017. No es longitud construida. No leí el informe: solo su referencia bibliográfica | [OFICIAL, publicación del INAH] SP/mun5/apaseos/INAH_ceramica_Cuicillos_Cuates_Arqueologia65.md, l.1128-1134 (bibliografía, Valdés Hernández 2017) |
| ~110 km | Ramal en la temporada abierta (ene-2017); y [CÁLCULO] 316 - 206 = 110 | [EMPRESA] bases de temporada abierta; informes anuales 2024 (p. 45) y 2025 (p. 42 PDF): "Villa de Reyes – North and Lateral 316 km" |
| ~120 km | [CÁLCULO] 326 - 206 = 120. El informe 2023 daba 326 km para norte y lateral; el de 2022 daba 206 km para el norte | [EMPRESA] SP/gto35/38_dl/2023/ar.pdf, p. 43 PDF (imagen, impresa 41): "326 km"; 2022/ar.pdf p. 44: "206 km" |

La atribución del "120" a esa resta es inferencia mía: la ficha de Global Energy Monitor en disco (SP/gto35/b24/gem/) es una página de verificación y no la reabrí. La empresa cambió su total de 326 km (2023) a 316 km (2024 y 2025) sin explicación localizada. Qué lo cerraría para la longitud construida: planos as-built o anexo del permiso de transporte.

**Confianza:** alta en qué mide cada documento; media en el origen del 120.

**Sustituciones:**

EXP l.26
- Actual: `| **120 km** |` (en la fila Lateral)
- Nuevo: `| **112.861 km autorizados** (la empresa: ~110 km; la ficha dice 120 km) |`

EXP l.424
- Actual: `- Longitud del ramal: 112 km (acta), 116.88 km (informe del INAH), unos 120 km (empresa).`
- Nuevo: `- Longitud del ramal (miden cosas distintas): **112.861 km autorizados** (ASEA 1054/2016, p. 6; [OFICIAL]), que el Acta 64 de Juventino Rosas y la sentencia 755/2025 dan como 112 km; 116.88 km es el cadenamiento "km 0+000-116+880" del título de un informe de prospección arqueológica de 2017 (citado en Arqueología 65; informe no leído), no una longitud construida; la empresa dio ~110 km en la temporada abierta de 2017, y sus informes anuales implican 120 km en 2023 (326 km norte+lateral menos 206 km del norte) y 110 km en 2024-2025 (316 menos 206) [EMPRESA] [CÁLCULO].`

EXP l.1556
- Actual: `(316 km juntos)`
- Nuevo: `(326 km juntos en el informe 2023; 316 km en los de 2024 y 2025)`

lineas_de_tiempo/eventos.csv, E0040, columna cifra
- Actual: `120 km (112 km según acta; 116.88 km según informe del INAH)`
- Nuevo: `112.861 km autorizados (ASEA); la ficha citada da 120 km (326-206, informe 2023); informes 2024-2025 implican 110 km`

GUANAJUATO_INDICE.md l.124
- Actual: `otras longitudes: 116.88 km (INAH), ~110 y ~120 km (empresa).`
- Nuevo: `otras cifras: 116.88 km (cadenamiento de prospección arqueológica 2017), ~110 km (empresa 2017, 2024-2025) y ~120 km (derivado del informe 2023).`

Nota: existe además "113 km" (EXP l.1701, registro del centro laboral); es la descripción de un registro sindical, no hace falta cambiarla.

---

## 10. Villagrán: 3,359.75 m contra 11-13 km

**Veredicto:** 3,359.75 m es lo que dice el documento oficial: la longitud "según plano" de la petición de cambio de uso de suelo de 2017. "Unos 11 km" y "once a 13 kilómetros" son de prensa de 2018 y no tienen respaldo documental localizado. Por qué difieren NO SE PUEDE DECIDIR. **Confianza:** alta en la cifra oficial.

**Fuentes:**
- [OFICIAL] SP/puntos/01_A_acta65/acta-65.pdf, p. 8 PDF (imagen): "Con una Longitud de 3,359.75 metros según plano"; trayecto "al norte del Municipio". La franja dice "10.00 (indicación de planos)", sin unidad.
- [PRENSA] Reporte Bajío, 2-may-2018 (texto completo en SP/gto35/hem18/data/reporte.json): el alcalde estimó "unos 11 kilómetros de terreno", franja de 20 m.
- [PRENSA, solo extracto] El Sol del Bajío, 3-may-2018: "cerca de once a 13 kilómetros del municipio" (evidencia/municipios_gto/villagran_jrosas_informe.md l.27).
- Indicio geométrico, no documento: mapas/ductos/LEEME_ramal_completo.md l.115 [CÁLCULO del repositorio con puntos de diseño ASEA y límites OpenStreetMap]: 3.71 km en Villagrán (atlas estatal 4.45 km). El mismo método da 17.03 km contra 17,164.48 m del acta en Juventino Rosas (con 5.47 km sin fuente).

**Lo cerraría:** el plano anexo al oficio PMV/DOP/DU/129-17, el dictamen y acta de 2018, la licencia o el as-built.

**Sustituciones:**

EXP l.1363
- Actual: `- **A cotejar, sin inferir:** los 3,359.75 m no coinciden con los "11 a 13 km" que da la prensa para Villagrán.`
- Nuevo: `- **Longitud:** el documento oficial da **3,359.75 m "según plano"** (Acta 065, p. 8). La prensa de 2018 habló de "unos 11 km" (estimación del alcalde, Reporte Bajío) y de "once a 13 kilómetros" (El Sol del Bajío, solo extracto) [PRENSA]; no se localizó documento que respalde esas cifras. El trazo de diseño de la ASEA medido en el repositorio da unos 3.71 km en el municipio [CÁLCULO, límites no oficiales]. No consta por qué difieren.`

EXP l.1728
- Actual: `3,359.75 m (oficio de 2017) frente a unos 11 km;`
- Nuevo: `3,359.75 m (oficio de 2017, cifra oficial) frente a unos 11 km (estimación del alcalde en prensa, sin documento);`

---

## 2. Salamanca: cruces de canales

**Veredicto:** 27 cruces. El 54 cuenta cada fila dos veces: en el texto del oficio 1302 hay 54 filas con 27 identificadores (R-306 a R-366), cada uno dos veces y con las mismas coordenadas (solo cambia el nombre de R-333 y R-345 entre las dos copias). Uno de los 27 es "CANAL DE TIERRA ARROYO FEO". Segundo hallazgo: en la misma línea, **Celaya son 24 canales** (no 23), más 3 arroyos y el Río de la Laja. Juventino Rosas 19 y San Luis de la Paz 12 + 27 arroyos cuadran. **Confianza alta.**

**Fuente [OFICIAL, texto extraído; el PDF no está en disco y su host está bloqueado, no cotejé imagen]:** evidencia/municipios_gto/ambos_ASEA_1302-2016_modificacion.md, tabla "cruces... en el Ramal Salamanca", l.1275-1595 (recuento propio por identificador). No se puede saber si la repetición viene del PDF o de la extracción; el conteo por identificador no cambia.

**Sustituciones:**

EXP l.1320
- Actual: `**Cruces con canales de riego** [conteo automático del agente sobre el oficio 1302/2016; verificar]: Salamanca 54, Celaya 23, Juventino Rosas 19, San Luis de la Paz 12 más 27 arroyos.`
- Nuevo: `**Cruces con canales de riego** [CÁLCULO: identificadores únicos en las tablas del oficio 1302/2016, texto extraído; falta cotejar contra la imagen]: Salamanca 27 (uno es "Canal de tierra Arroyo Feo"; la cifra previa de 54 contaba cada fila dos veces), Celaya 24, Juventino Rosas 19, San Luis de la Paz 12 (más 27 arroyos).`

IMPACTO_AMBIENTAL.md l.180 y EXP l.2123: ya dicen 27; sin cambio. GUANAJUATO_INDICE.md l.18 (1 / 26 / 9): coherente.

Aviso lateral: evidencia/municipios_gto/agua_estado_gto_informe.md l.25 da Villagrán 6; yo cuento 5 identificadores (R-267, R-270, R-274, R-297, R-320), igual que IMPACTO_AMBIENTAL.md. Sustituir `Villagrán 6` por `Villagrán 5` y `Total aproximado: 111` por `Total: 110` [CÁLCULO: 111 - 1]. Ojo: IMPACTO_AMBIENTAL da 109 canales porque cuenta "Arroyo Feo" como arroyo.

---

## 13. Central de ciclo combinado de Salamanca: capacidades y gas

**Veredicto:** ambas series son correctas; miden cosas distintas. No promediar.

| Cifra | Qué mide | Fuente |
|---|---|---|
| 757 MW | "capacidad neta a instalar" en la evaluación de impacto social | [OFICIAL, CFE] SP/gto35/49_dl/nexi/Sal_EIAreport2.pdf, p. 10 PDF (impresa 9), imagen |
| 878.83 MW ± 10 % (bruta 896.67) | Capacidad instalada neta descrita en la autorización ambiental, en condición media anual según la MIA | [OFICIAL] SEMARNAT SGPA/DGIRA/DG/05382, p. 5 de 92 (Sal_Certificate1.pdf, imagen); "media anual": SP/gto35/49_dl/nexi/C1.txt l.6443 |
| 927.10 MW | Capacidad instalada de la central que entró en operación en 2025 | [OFICIAL, CFE] informe anual 2025 presentado a la BMV, p. 68 (SP/gto35/29_dl/bmv/infoanua_1553117_2025_1/): "927.1 MW"; boletín 13-ene-2025 (citado en informe del repositorio) |
| 958.18 MW | Cifra de un boletín CFE del 23-mar-2026; no explica la diferencia. No lo reabrí | [OFICIAL, vía evidencia/gto_tareas/29_2026_a_fondo.md l.26] |
| 119 MMPCD | Estimación de gas que "se requerirán" para la planta de 757 MW | EIS, p. 10 PDF (imagen) |
| 137.95 MMPCD | Consumo "al 100 % de carga" de la planta de 878.83 MW | 05382, p. 8 de 92 y p. 15 (imagen) |
| 245 MMPCD | Capacidad de alimentación de la estación, según la EIS | EIS, p. 10 PDF |
| 254 MMPCD | Flujo de diseño de la EMRyC del ramal hacia la termoeléctrica (2016) | ASEA 1054/2016 (texto, evidencia/municipios_gto/ambos_ASEA_1054-2016_resolutivo_MIA.md l.251) |

Ninguna cifra de gas es volumen entregado. 245 y 254 son de documentos distintos; no sé si es una diferencia real o una errata. No localicé el consumo de la central de 927.10 MW; lo cerraría el balance por punto de entrega (CENAGAS/CFE) o una ficha técnica de la central.

**Confianza:** alta (958.18: media).

**Sustituciones:**

GUANAJUATO_INDICE.md l.126
- Actual: `137.95 MMPCD, 878.83 MW; la evaluación social dice 119 MMPCD (estación hasta 245) y 757 MW; construida 927.10 MW.`
- Nuevo: `878.83 MW netos ± 10 % y 137.95 MMPCD al 100 % de carga (autorización ambiental 2019); la evaluación social estimó 757 MW y 119 MMPCD (estación hasta 245); construida 927.10 MW (CFE 2025; un boletín CFE de mar-2026 da 958.18 MW). Son cifras de etapas distintas, no volúmenes entregados.`

EXP l.2327
- Actual: `137.95 MMPCD a plena carga.`
- Nuevo: `137.95 MMPCD al 100 % de carga, para la central de 878.83 MW netos ± 10 % descrita en ese oficio.`

EXP l.2328
- Actual: `suministro por el Ramal Salamanca, 119 MMPCD; estación de hasta 245 MMPCD.`
- Nuevo: `suministro por el Ramal Salamanca, 119 MMPCD estimados para una central de 757 MW netos; estación de hasta 245 MMPCD. La central construida es de 927.10 MW (CFE, informe anual 2025, p. 68); no se localizó su consumo.`

---

## Cierre de la lista de contradicciones

En GUANAJUATO_INDICE.md, sección "Contradicciones vistas al organizar": al aplicar lo anterior, marcar como resueltas los puntos 1, 2, 6 y 11 (11 es la tarea 13); el punto 10 queda "cifra oficial 3,359.75 m; prensa sin respaldo, causa no establecida".
