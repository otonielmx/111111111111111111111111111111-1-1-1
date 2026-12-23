# 23. Periódico Oficial de Guanajuato y Diario Oficial de la Federación, 2015-2026

Consulta: 23-dic-2026. Todo lo citado abajo es [OFICIAL] y leído en la fuente (texto del PDF o de la nota), salvo donde se indica.

## Método

**Periódico Oficial de Guanajuato (PO)**
- El sitio periodico.guanajuato.gob.mx no tiene buscador de texto: solo filtra por año, número, parte, inciso y fecha (leído en el código del sitio). La raíz de backperiodico da 404, pero su API responde.
- Lista por año: `https://backperiodico.guanajuato.gob.mx/api/Periodico/BusquedaPeriodicoPublicacion/{año}/null/null/null/null/0/0`
- PDF: `https://backperiodico.guanajuato.gob.mx/api/Periodico/DescargarPeriodicoId/{id}`
- Se bajaron los 8,591 ejemplares que la API lista para 2015-2026 (último: 23-dic-2026), sin fallos registrados, 887,530 páginas, y se buscó en el texto de todas: "gas natural de la Huasteca", "TGNH", "TransCanada", "TC Energ-", "Tula-Villa de Reyes", "gasoducto Tula", "gasoducto ... Villa de Reyes", "Ramal Salamanca", "G/19897".
- Límite: 480,441 páginas (54%, [CÁLCULO] 480,441/887,530) tienen menos de 150 caracteres (imagen o blanco). Solo se reconocieron con OCR 592, elegidas por sumarios de los nueve municipios; no hubo coincidencias. 89 ejemplares con 6,412 páginas de letra mal codificada se decodificaron y se revisaron, sin coincidencias de la empresa.
- Textos reutilizables: `scratchpad/gto35/po23/gto/txt/{id}.gz`; índices en `po23/gto/idx/`.

**Diario Oficial (DOF)**
- sidof.segob.gob.mx sí tiene búsqueda de texto completo (Búsqueda avanzada, "Contenido", frase exacta o todas las palabras): POST a `/busqueda/CargaNotasAvanzadas/` con `tipoBus=C`, `textoBus`, `fechaIni=01-01-2015`, `fechaFin=23-12-2026`, `tipoTexto=F|Y` y la lista `idOrg` de poderes (sin `idOrg` devuelve 0).
- Texto de cada nota: `/notas/docFuente/{id}`. Ejemplar completo en PDF (da la página): `/notas/getNewsletter/{fecha}/Matutina/{id de diario}`.
- www.dof.gob.mx no se usó (su certificado no coincide con el nombre).

## A. Periódico Oficial: publicaciones que nombran a la empresa o al ducto

Enlace: `https://backperiodico.guanajuato.gob.mx/api/Periodico/DescargarPeriodicoId/` + id.

| Fecha | No., parte, sección, pág. | Autoridad o emisor | Acto | Firmante y cargo | PDF |
|---|---|---|---|---|---|
| 7-jul-2020 | 135, 1a, Sección Judicial, p. 10 | TGNH (aviso) | Tarifas máximas, permiso G/19897/TRA/2017, Tuxpan-Villa de Reyes (fechado 17-mar-2020) | Leonardo Robles Castillo, apoderado | [13514](https://backperiodico.guanajuato.gob.mx/api/Periodico/DescargarPeriodicoId/13514) |
| 8-nov-2021 | 222, 1a, Sección Judicial, p. 1 | TGNH (aviso) | Tarifas máximas, mismo permiso (fechado 8-mar-2021) | Leonardo Robles Castillo, apoderado | [14313](https://backperiodico.guanajuato.gob.mx/api/Periodico/DescargarPeriodicoId/14313) |
| 5-sep-2023 | 177, 1a, Sección Judicial, p. 2 | TGNH (aviso) | Tarifas máximas; cita oficio CRE UH-250/24705/2023 (fechado 7-jun-2023). Tula-Villa de Reyes: 8.8396 pesos/GJ/día | Claudia Fabiola Peto Ramírez, apoderada | [15864](https://backperiodico.guanajuato.gob.mx/api/Periodico/DescargarPeriodicoId/15864) |
| 6-ago-2025 | 156, 1a, p. 4 | TGNH, S.A. de C.V. (aviso) | Tarifas máximas; resolución CNE/RES/050/2025 (fechado 29-jul-2025). Tula-Villa de Reyes: 9.7555 pesos/GJ (cargo por capacidad) | Tomasz Budny, apoderado | [17594](https://backperiodico.guanajuato.gob.mx/api/Periodico/DescargarPeriodicoId/17594) |
| 1-sep-2025 | 174, 3a, p. 26 | Ayuntamiento de Dolores Hidalgo (municipio fuera de los nueve) | Programa municipal de prevención: mención de contexto, "gasoducto Tula-Villa de Reyes 686 mmpcd". No es acto sobre el ducto | Adrián Hernández Alejandri, presidente municipal (firma la promulgación, p. 4) | [17787](https://backperiodico.guanajuato.gob.mx/api/Periodico/DescargarPeriodicoId/17787) |
| 7-ago-2026 | 157, 2a, p. 54 (plano) | Municipio de León, Dirección General de Desarrollo Urbano (fuera de los nueve) | Modificación al permiso de venta, Parque Industrial Colinas de León II. El plano anexo rotula un polígono "TRANSCANADA 100,000.000 m2" y dibuja una línea "GAS" en otra parte del parque. Ver nota | Hugo Salvador García Guzmán, director general de Desarrollo Urbano; Sergio Humberto Domínguez Torres, director de Fraccionamientos (p. 53) | [18475](https://backperiodico.guanajuato.gob.mx/api/Periodico/DescargarPeriodicoId/18475) |

Antecedente ya en el expediente, sin nombrar a la empresa: 26-jul-2017, PO 119 2a, pp. 129-130, Salamanca dona 217.22 m2 en El Divisador (Antonio Arredondo Muñoz, presidente municipal; José Miguel Fuentes Serrato, secretario del Ayuntamiento), [11162 en la lista previa](https://periodico.guanajuato.gob.mx/downloadfile?dir=anio_2017&file=PO%20119%202da_20170726_1428_5.pdf).

**Nota sobre el plano de León** (pista nueva, sin relación establecida con el ducto): es un rótulo en un plano; el texto del acuerdo revisado no menciona a TransCanada, ni se sabe si es propietaria, compradora, ex propietaria o un rótulo heredado, ni qué sociedad del grupo sería. No confundir con las escrituras de áreas de donación citadas en p. 51, que son otra cosa. El plano de 2022 del mismo parque (PO 152, 2-ago-2022, p. 121) es una imagen en la que no pude leer ese rótulo. Falta consultar el folio real en el Registro Público de León.

### Resultado por año, PO

| Año | Ejemplares | Páginas / sin texto | Resultado (método: texto completo de todas las páginas con texto) |
|---|---|---|---|
| 2015 | 561 | 57,720 / 45,337 | Sin publicaciones localizadas. Cobertura débil: 79% sin texto |
| 2016 | 555 | 60,266 / 48,226 | Sin publicaciones localizadas; cobertura débil |
| 2017 | 714 | 96,268 / 60,101 | Sin mención de la empresa (solo el antecedente de Salamanca) |
| 2018 | 884 | 117,668 / 53,228 | Sin publicaciones localizadas |
| 2019 | 710 | 76,892 / 41,334 | Sin publicaciones localizadas (las listas de 2019 sí salen en el DOF) |
| 2020 | 704 | 60,662 / 37,475 | 1 (PO 135) |
| 2021 | 743 | 70,960 / 46,938 | 1 (PO 222) |
| 2022 | 766 | 78,724 / 36,166 | Sin publicaciones localizadas |
| 2023 | 743 | 71,884 / 26,181 | 1 (PO 177) |
| 2024 | 781 | 74,712 / 31,982 | Sin publicaciones localizadas |
| 2025 | 761 | 70,124 / 32,328 | 2 (PO 156 y 174) |
| 2026 | 669 | 51,650 / 21,145 | 1 (PO 157) |

**Ayuntamientos, tribunales:** no localicé en texto, sumarios revisados ni OCR dirigido ningún acuerdo de los nueve municipios (uso de suelo, donación, desafectación, convenio) ni edicto judicial o agrario que nombre a la empresa o al ducto. "Ramal Salamanca": cero coincidencias. No equivale a que no existan (ver límite de OCR; además un acto puede no nombrar a la empresa).

## B. Diario Oficial de la Federación

Nota: `https://sidof.segob.gob.mx/notas/{id}`. PDF: `https://sidof.segob.gob.mx/notas/getNewsletter/` + ruta. Todas matutinas. Página = la impresa en el ejemplar.

| Fecha | Sección, pág. | Emisor | Acto | Firmante | Nota / PDF |
|---|---|---|---|---|---|
| 14-jul-2015 | 2a, pp. 4, 31-32, 49, 61 | Secretaría de Economía | Resolución preliminar antidumping de tubería de acero; TGNH figura como importadora | Ildefonso Guajardo Villarreal, secretario (fechada 10-jul) | 5400400 / 14-07-2015/Matutina/265141 |
| 11-ago-2015 | 4a, p. 8 | CFE, Gerencia de Abastecimientos | Convocatoria LPSTGN-003/2015, transporte de gas en el tramo Tula-Villa de Reyes; inicio programado del servicio 31-dic-2015 (no nombra a TGNH) | César Morales Ríos, gerente de Abastecimientos | 5403382 / 11-08-2015/Matutina/265541 |
| 6-oct-2015 | 3a, desde p. 4 | ASEA | Respuesta a comentarios a PROY-NOM-007-SECRE-2015; comenta "TRANSCANADA" (incluye TGNH) | Carlos de Regules Ruiz-Funes, director ejecutivo de ASEA | 5410651 / 06-10-2015/Matutina/266341 |
| 20-abr-2016 | 2a, pp. 3-4, 35 | Secretaría de Economía | Resolución final antidumping; TGNH importadora | Ildefonso Guajardo Villarreal (7-abr) | 5433848 / 20-04-2016/Matutina/269361 |
| 26-abr-2016 | 2a, p. 111 | TGNH | Tarifas G/160/TRA/2004 (Naranjos-El Sauz; no es este ducto) | Lorena Ann Patterson, apoderada | 5434584 / 26-04-2016/Matutina/269442 |
| 11-jul-2016 | 2a, pp. 59-60 | Secretaría de Economía | Examen de cuotas compensatorias; menciona proyectos Tula-Villa de Reyes y "Ramal-Villa de Reyes" como mercado de tubería | Ildefonso Guajardo Villarreal (24-jun) | 5444252 / 11-07-2016/Matutina/270761 |
| 1-feb-2018 | 2a, p. 128 | TGNH | Tarifas G/160 (no es este ducto) | Eva Ribera Bosch, apoderada | 5512023 / 01-02-2018/Matutina/280262 |
| 22-mar-2018 | 3a, p. 74 | Pemex | Fallo a Transcanada Turbines, Ltd.: inspección de un generador de gas, 2,254,000.00 USD (no es este ducto) | Manuel Guillermo Abreu Field, especialista técnico | 5517095 / 22-03-2018/Matutina/280784 |
| 18-feb-2019 | 1a, p. 117 | TGNH | Tarifas G/160 (no es este ducto) | Leonardo Robles Castillo, apoderado | 5550560 / 18-02-2019/Matutina/281624 |
| 22-feb-2019 | 2a, p. 93 | TGNH | Primera lista localizada G/19897, Tuxpan-Villa de Reyes. Tula-Villa de Reyes: 3.30264 pesos/GJ/día | Leonardo Robles Castillo (19-feb) | 5550975 / 22-02-2019/Matutina/281628 |
| 22-abr-2020 | única, p. 143 | TGNH | Tarifas G/19897: 3.39606 | Leonardo Robles Castillo (28-feb) | 5592099 / 22-04-2020/Matutina/286322 |
| 5-abr-2021 | única, p. 9 | Secretaría de Economía | Inicio de examen de cuotas; TGNH importadora | Tatiana Clouthier Carrillo, secretaria (24-mar) | 5615146 / 05-04-2021/Matutina/291681 |
| 11-jun-2021 | única, p. 367 | TGNH | Tarifas G/19897: 8.0325 | Leonardo Robles Castillo (8-mar) | 5620998 / 11-06-2021/Matutina/292801 |
| 22-abr-2022 | única, p. 373 | TGNH | Tarifas G/160 (no es este ducto) | Leonardo Robles Castillo | 5649908 / 22-04-2022/Matutina/298501 |
| 16-ago-2023 | única, p. 109 | TGNH | Tarifas G/19897: 8.8396 (fechado 7-jun) | Leonardo Robles Castillo | 5698724 / 16-08-2023/Matutina/307621 |
| 22-nov-2024 | única, p. 359 | TGNH, S.A. de C.V. | Tarifas G/160 (no es este ducto) | Claudia Fabiola Peto Ramírez | 5743567 / 22-11-2024/Matutina/317621 |
| 18-sep-2025 | única, p. 161 | TGNH, S.A. de C.V. | Tarifas G/19897; Tula-Villa de Reyes 9.7555 (fechado 29-jul) | Leonardo Robles Castillo | 5768086 / 18-09-2025/Matutina/323123 |
| 17-oct-2025 | no verificada | SENER | Plan del sector eléctrico: menciona a TC Energy por el gasoducto marino (no es este ducto) | Luz Elena González Escobar, secretaria | 5770297 |
| 7-sep-2026 | única, p. 108 | SENER | Plan del sector hidrocarburos: proyecto "Re-Tula - Villa de Reyes Sur", Hidalgo y Querétaro, 36", 110 km, 886 (MMpcd), "en planeación en espera de la obtención de los derechos de vía" (no menciona a TGNH en ese pasaje ni a Guanajuato) | Luz Elena González Escobar, secretaria | 5798065 / 07-09-2026/Matutina/329505 |

Excluidas: avisos de Fermaca/Esentia (gasoducto Villa de Reyes-Aguascalientes-Guadalajara, permiso G/20157: 18-feb-2019, 14-sep-2020, 15-ago-2023, 13-oct-2025, 21-may-2026); TC Energy citada como cliente de una consultora (9-abr-2025); "Huasteca" turística o regional.

### Resultado por año, DOF (método: texto completo en sidof)

| Año | Resultado |
|---|---|
| 2015 | 3 notas (antidumping, convocatoria CFE, NOM) |
| 2016 | 3 (antidumping final, tarifas G/160, examen de cuotas) |
| 2017 | Sin publicaciones localizadas |
| 2018 | 2 (tarifas G/160, fallo Pemex) |
| 2019 | 2 (tarifas G/160 y G/19897) |
| 2020 | 1 (G/19897) |
| 2021 | 2 (antidumping, G/19897) |
| 2022 | 1 (G/160) |
| 2023 | 1 (G/19897) |
| 2024 | 1 (G/160) |
| 2025 | 2 (G/19897, plan eléctrico) |
| 2026 | 1 (plan de hidrocarburos) |

En el DOF no localicé edictos judiciales o agrarios sobre este ducto. Pendiente anterior resuelto: el amparo 1602/2019 (DOF 5-abr-2021, nota 5615205) es un edicto de un juzgado de Puebla que no menciona a la transportadora en su texto; la coincidencia del extracto de buscador venía de la resolución antidumping del mismo ejemplar (p. 9).

## Hallazgos para cotejar (sin inferir)

1. El mismo aviso de 7-jun-2023 aparece firmado por Claudia Fabiola Peto Ramírez en el PO (5-sep-2023) y por Leonardo Robles Castillo en el DOF (16-ago-2023).
2. El de 29-jul-2025 aparece firmado por Tomasz Budny en el PO (6-ago-2025) y por Robles Castillo en el DOF (18-sep-2025). La fecha del PO es anterior a la del DOF, aunque el propio aviso dice que las tarifas rigen tras publicarse en el DOF.
3. Rótulo "TRANSCANADA 100,000.000 m2" en el plano de León (2026).
4. SENER (7-sep-2026) lista una nueva ruta Tula-Villa de Reyes Sur en planeación.

## No se pudo establecer
- Contenido de las páginas escaneadas del PO no reconocidas (la mayoría), en especial 2015-2016. El OCR dirigido se eligió por sumarios leídos automáticamente: pudo omitir entradas.
- Relación del polígono de León con la empresa.
- Número de edición del DOF (se identifica por fecha, sección e id).

## Hosts bloqueados
- dof.gob.mx (sin www): 403 del proxy. www.dof.gob.mx: certificado no coincide; no se forzó. periodico, backperiodico y sidof: accesibles.

## Consultas que requieren trabajo manual
- Registro Público de la Propiedad de León: folio del polígono de 100,000 m2 en Parque Industrial Colinas de León II.
- OCR completo de las páginas sin texto del PO (unas 480 mil), o al menos de sumarios y actas municipales 2016-2018.
