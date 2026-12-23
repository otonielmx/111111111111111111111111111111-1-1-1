# 35. Enlaces caídos, recuperación, subdominios y trampas de extracción

Corte: 23-dic-2026. No se editó el repositorio ni se hizo commit. Carpeta: `/tmp/claude-0/s/835588926057/scratchpad/gto35/`

## Resumen (diez líneas)

1. Apaseo el Alto: el OCR de 170 de 188 actas es en su mayoría ilegible (páginas escaneadas de lado). Ningún "sin mención" sobre esas páginas vale hasta repetir el OCR girando la imagen.
2. Apaseo el Grande: las actas 066 (15-nov-2017) y 071 (20-dic-2017) están truncadas, con 0 caracteres. Nunca se leyeron, y su huella en la cadena de custodia es la del archivo truncado.
3. 1,575 URL: 1,028 vivas, 11 movidas más las 4 actas de Juventino reubicadas, 36 en sitio caído; el resto no se probó o no se pudo verificar.
4. Bajas confirmadas con 404: la MIA y el resolutivo 13HI2016G0024 en SEMARNAT (solo probado por https). Hay copias locales cuya huella coincide con la cadena de custodia.
5. Juventino Rosas, actas 62, 63 y 64: la URL vieja da 404; en la ruta nueva bajé archivos idénticos a la copia previa. Del acta 51 hay copia local.
6. TC Energy: la nota "building relationships in Mexico through safety" (19-nov-2021) ya redirige al índice; no hallé copia.
7. Subdominios: no hubo transparencia de certificados. `crt.sectigo.com` no es un buscador (es OCSP/AIA) y `crt.sh` no está permitido.
8. Trampas: verificación "Un momento..." (juventinorosas, sji), enlace señuelo de Imunify (tesorería de San Luis de la Paz) y varios robots.txt que excluyen a ClaudeBot (entre ellos aseg.gob.mx, cfenergia, corregidora, jornada).
9. Custodia: las 294 huellas SHA-256 citadas en el repo tienen copia local idéntica.
10. Se auditaron 85,254 archivos (33 GB); otros agentes seguían escribiendo en el scratchpad, así que la foto no es cerrada.

## Parte 1. Enlaces (`35_enlaces.csv`)

| Clase | URL |
|---|---|
| Viva (el 200 no siempre prueba el contenido) | 1,028 |
| Host no permitido, no probada | 236 |
| No verificable: página de verificación | 94 |
| Rechazada por el propio sitio (401/403/405; no es baja) | 61 |
| Certificado inválido, no se abrió | 41 |
| No probada por robots.txt | 37 |
| Sitio caído (sin respuesta, 502, 504) | 36 |
| Cita incompleta o plantilla (no es un enlace) | 27 |
| Movida (la URL nueva está en el CSV; 4 son las actas de Juventino) | 11 |
| Eliminada (404) | 2 |
| Eliminada (redirige al índice) | 1 |
| Pide inicio de sesión | 1 |

Cómo leerlo:
- El expediente creció durante el trabajo; 200 URL nuevas se probaron en una segunda pasada.
- El proxy no admite http: las URL http que dieron 405 se probaron por https.
- En Drive, robots.txt excluye `/uc`; la existencia se comprobó en `/file/d/ID/view`.
- Tres URL de Drive terminan en guion bajo; sin él dan 404. Conviene citarlas como `<URL>` para que el guion no se pierda.
- juventinorosas empezó a responder con verificación tras unas pocas peticiones. El script siguió pidiendo sus demás URL (una vez cada una) y todas devolvieron la verificación; no se resolvió ni se rodeó.
- `marcia.impi.gob.mx` (143 URL) y `sidof.segob.gob.mx` (149) devuelven el mismo título genérico: el 200 no confirma la ficha o la nota.

Sitios caídos principales: salamanca.gob.mx (y gaceta y transparencia), mpiovillagrangto.gob.mx y .mx, villagrangto.gob.mx, sandiegodelaunion.gob.mx, periodicooficial.guanajuato.gob.mx, gaceta.congresogto.gob.mx, portal.cfe.mx, tcmas.mx, transparencia.celaya.gob.mx, proyectosmexico (504). "Caído" significa que no respondió desde esta sesión; puede ser bloqueo geográfico.

## Parte 2. Recuperación (`35_recuperacion.csv`, `35_recuperado/MANIFIESTO.csv`, `35_archivo_web.csv`)

| Qué | Vía | Resultado | SHA-256 (inicio) |
|---|---|---|---|
| JR acta 62 | (a) `/townhall/media/decentralized_fraction_reports/ACTA62.pdf` | igual a la copia previa | 1bc8c234fa40 |
| JR acta 63 | (a) ídem | igual | 0eab9c0bc664 |
| JR acta 64 | (a) ídem | igual | 493e4d1209a8 |
| JR acta 51 | (c) `mun5/vjr3/pdf/J_ACTA51.pdf` | hoy la descarga devolvió verificación | 7b5b721c3401 |
| MIA (682 pp.) | (c) `scratchpad/mia/MIA_13HI2016G0024_estudio.pdf` | coincide con la custodia | a6921a47ef6d |
| Resolutivo ambiental (90 pp.) | (c) `scratchpad/mia/RESOLUTIVO_13HI2016G0024.pdf` | coincide con la custodia | dd09da2dff98 |
| Villagrán actas 61, 65, 71 | (a) villagrangto.wordpress.com | redirige y responde | en CSV |
| CFE, 4 actas del Comité de Transparencia y boletín Salamanca | (c) solo texto convertido (`.md`), no el PDF original | ver CSV | en CSV |

- Las coincidencias hechas solo por nombre de archivo van marcadas "verificar contenido".
- No hallé copia de: contrato SE-DM-TUVR-003-2016 (la local está vacía), testigo social LPSTGN-004-15 (la del repo es la 003-15, otra licitación), nota de TC Energy de 2021 (tampoco en su sitemap), nota de salamanca.gob.mx sobre el camino a El Divisador, actas de mpiovillagrangto.
- Para el archivo web (no abierto): `35_archivo_web.csv` trae la URL exacta y la fecha de interés. Algunas fechas son solo la de consulta.

## Parte 3. Subdominios (`35_subdominios.csv`, 258 filas, 61 permitidos)

Las fuentes fueron los enlaces en páginas ya bajadas y los nombres (SAN) del certificado vigente de los hosts permitidos. **Primera y última fecha de transparencia de certificados: no disponibles.** El CSV solo da la vigencia del certificado actual. La columna de menciones incluye algunos nombres que vienen de texto, no de enlaces.

| Estado de los permitidos | Hosts (ejemplos) |
|---|---|
| Responden (17) | apaseoelgrande, www.celaya, elmarques, juventinorosas, sji, sanluisdelapaz (y transparencia.), www.guanajuato, boletines., periodico., finanzas., iplaneg., tcenergia, tcenergy |
| Sin respuesta o sin conexión (27) | salamanca (todos), mpiovillagrangto (todos), villagrangto, varios *.guanajuato, gaceta.congresogto |
| Certificado inválido (6) | congresogto, www.cfe.mx, app.cfe.mx, cuentapublica.celaya |
| Excluidos por robots (5) | aseg, corregidora, cfenergia |
| Rechazan (4), 404 (1), otro (1) | transparencia., paot. y portaldgi.guanajuato; portales-transparencia.cfe.mx; backperiodico (raíz 404); apaseoelaltogto (error) |

**Para pedir permiso (no abiertos):**

| Subdominio | Para qué |
|---|---|
| transparencia.elmarques.gob.mx | transparencia (51 menciones) |
| transparencia.corregidora.gob.mx | transparencia (ojo: el dominio principal excluye a ClaudeBot) |
| cuentapublica.salamanca.gob.mx, ptransparencia.salamanca.gob.mx | cuenta pública y transparencia |
| portal.celaya.gob.mx, tesoreria.celaya.gob.mx, acciones.celaya.gob.mx | tesorería y obras |
| atlasderiesgos.celaya.gob.mx, proteccioncivil. y seguridad.guanajuato.gob.mx | ductos y riesgos |
| villagran.guanajuato.gob.mx | portal municipal alterno (218 menciones) |
| sg., cuentapublica., obrapublica., mapas.ecologia. (guanajuato.gob.mx) | gobierno, cuenta, obra, cartografía |
| legislaturalxii., digitalizacion., datos. (congresogto.gob.mx) | archivo del Congreso |
| informes.aseg.gob.mx | auditorías (revisar antes su robots.txt) |
| transparencia.asea.gob.mx | transparencia ASEA |
| cs21.apaseoelgrande.gob.mx, msc.cfe.mx | uso no comprobado |

Además: **crt.sh** (para la enumeración que no se pudo hacer) y **web.archive.org**.

## Parte 4. Trampas (`35_trampas.csv`, 1,521 filas)

| Tipo | Casos | ¿Afecta citas? |
|---|---|---|
| Actas con OCR ilegible en más de la mitad de las páginas | 181 (170 Alto, 11 Grande) | Sí |
| PDF truncados | 6 (2 de Apaseo el Grande, 3 de Congreso/otros en `gto35/`, 1 de SJI: `mun5/sji3/pdf/2022_04_ACTA-NO.-12-ORD.pdf`) | Sí los de Apaseo; los demás, revisar |
| Extensión PDF que no es PDF | 157 | Uno de ellos es la ASF 502, con copia buena aparte |
| Hojas o documentos que son HTML | 105 | Descargas fallidas |
| Archivos vacíos | 102 | Incluye el contrato de proyectosmexico |
| Páginas de error, verificación o respuesta de error guardadas | 126 + 60 + 29 | 118 son de la tesorería de San Luis de la Paz, ya listada como pendiente |
| Mismo contenido bajo nombres o periodos distintos | 730 grupos (421 cuentas de Villagrán o Juventino en `mun5/vjr3`, 138 en `34_villagran`, 127 en `mun5/agua`) | Revisar el periodo antes de citar cifras de esos archivos |
| URL que entrega otro documento | RoS 2023 y 2024 de TC Energy entregan el informe 2025 | No las actuales (usan 2025 y 2026) |
| Tamaño menor al declarado | 0 de 8 con cabeceras guardadas | No |
| Fecha del PDF anterior a la sesión (actas de los Apaseos) | 0 | No |

"Sin cita directa localizada" en el CSV significa que el cruce fue por nombre de archivo; no prueba que nadie dependa de él.

**Robots.txt que excluyen automatización** (desde ahora no automatizar; lo ya obtenido no queda falso): aseg.gob.mx, www.cfenergia.com, www.corregidora.gob.mx y avcnoticias (ClaudeBot y anthropic-ai), www.jornada.com.mx y revistas.inah.gob.mx (ClaudeBot), www.pemex.com (todos), dof.gob.mx (`/nota_detalle.php?`), drive.google.com (`/uc`), periodico.hidalgo.gob.mx y datos.gob.mx (rutas), zonafranca.mx (no leído). El repo tiene PDF de cfenergia en `evidencia/cfenergia/`, y varias actas se bajaron por `/uc`.

## Citas a re-verificar, por prioridad

| # | Cita | Qué hacer |
|---|---|---|
| 1 | Expediente líneas 1275 y 1407-1409; `apaseos_informe.md`: "sin mención" o "ningún donativo" en actas de Apaseo el Alto | Repetir OCR girando 270° (probado en una página: queda legible) y volver a buscar gasoducto, TransCanada, donativo y ambiente |
| 2 | Actas 066 y 071 de Apaseo el Grande | Bajarlas a mano (URL en `apaseos_informe.md:359-360`) y leerlas |
| 3 | Actas de Apaseo el Grande con OCR malo (11) | Repetir OCR |
| 4 | Expediente:126 y cronología:166: resolutivo y MIA en SEMARNAT | Añadir que la URL dio 404 y citar la huella de la copia |
| 5 | Actas de Juventino Rosas en `JuventinoRosas_licencias_TGNH_filas.md` | Cambiar a la URL nueva |
| 6 | Notas del DOF por SIDOF y fichas de Marcanet | Abrir las que sostengan un dato; el 200 no basta |
| 7 | Citas a CFE (www.cfe.gob.mx, app.cfe.mx, www.cfe.mx) sin copia local | El sitio rechaza o el certificado falla; guardar el PDF a mano |
| 8 | Nota TC Energy 19-nov-2021 (`25_barrido_2022_2019.md:44`) | Marcar como retirada de esa URL; buscar en archivo web |
| 9 | Cifras tomadas de cuentas mensuales de Villagrán o Juventino | Confirmar que el archivo corresponde al mes citado |

## No se pudo establecer
- Fechas de certificados por subdominio y subdominios no enlazados.
- Si los "caídos" están dados de baja o solo no responden desde esta sesión.
- Si las actas ilegibles mencionan el ducto.
- Estado de los enlaces tras certificado inválido: los servidores de cofece, cuentapublica.celaya y tribunalesagrarios no mandan el intermedio y no pude obtenerlo (`cacerts.rapidssl.com` y `cacerts.geotrust.com` solo sirven http). El de www.cjf.gob.mx es de un emisor Fortinet y venció.

## Hosts bloqueados
`web.archive.org` y `crt.sh` (no permitidos). Los demás hosts no permitidos quedaron sin probar y están en `35_enlaces.csv`.

## Trabajo manual
Abrir las URL de `35_archivo_web.csv`; bajar las actas 066 y 071; guardar en PDF los boletines y actas de CFE; decidir qué subdominios permitir.

Nota de método: para CFE y proyectosmexico, con el servidor sin intermedio TLS, se añadió el intermedio oficial del emisor (crt.sectigo.com, cacerts.digicert.com) a un paquete local; la verificación siguió activa. Tras completarla, CFE respondió 403 y proyectosmexico 504.
