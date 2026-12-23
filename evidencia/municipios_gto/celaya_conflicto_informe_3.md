# Conflicto en Celaya por el ramal Salamanca (TGNH / TC Energía): tercera pasada
Corte: 23-dic-2026. Complementa `celaya_conflicto_informe.md` y `_2.md`; no repite lo ya consignado.
Archivos: `/tmp/claude-0/s/835588926057/scratchpad/mun5/celaya3/`. Huellas: `celaya3/SHA256SUMS_dl.txt`.

## 0. Resultado
- **Ninguno de los dos sitios permitidos abrió.** No hay acuerdos judiciales, ni acta de factibilidad de 2017, ni permiso de 2019.
- En `www.celaya.gob.mx` (responde ahora) hay un juego de obligaciones de transparencia (formato LTAIPG art. 26) que las pasadas anteriores no listan como revisado. Cubre sobre todo 2021 en adelante. **Sin mención del ducto ni de la empresa** (búsqueda de términos).
- Judicial: solo pistas por extracto de buscador, sin abrir. La más útil es un edicto en el DOF del 5-abr-2021; `dof.gob.mx` está bloqueado.

## 1. Sitios pedidos
| Sitio | Qué pasó | Qué se intentó |
|---|---|---|
| https://transparencia.celaya.gob.mx | El proxy acepta el CONNECT (200) y la conexión se reinicia durante el saludo TLS. Con Chromium: 502 "upstream request failed". No es un 403 de política | curl (TLS normal y 1.2), varios intentos espaciados; Playwright. HTTP simple: el proxy responde 405 |
| https://www.cjf.gob.mx | Falla la verificación del certificado: la cadena es autofirmada (emisor Fortinet, `FGT3KDT418800676`) y el certificado de `www.cjf.gob.mx` venció el 8-nov-2026. Con Chromium: 502 | openssl s_client, curl, Playwright. No se desactivó la verificación |

- No se usó Firecrawl, caché ni archivo web para abrir ninguno de los dos.
- La causa no está establecida. En el caso del CJF el certificado parece de un equipo de inspección de red; no se sabe de quién.
- `www.celaya.gob.mx` enlaza a `transparencia.celaya.gob.mx/marco-normativo-fraccion-1/`. No consta que ese subdominio tenga actas o licencias; no se pudo ver.

## 2. Municipio: lo revisado en esta pasada [OFICIAL]
Base: https://www.celaya.gob.mx/unidad-transparencia/obligaciones/ . Archivos servidos por `drive.google.com/uc?export=download&id=` (relación sección, año e id en `celaya3/links_ids.tsv`).

Secciones: actas de consejos consultivos; donaciones; convenios de coordinación y concertación; concesiones, contratos, convenios, permisos y licencias; ingresos recibidos; resoluciones y laudos; comité de transparencia; información relevante; inventario de bienes; auditorías; mecanismos de participación; estudios; adjudicaciones, invitaciones y licitaciones; programas de apoyos; recomendaciones; catálogo de archivo; servicios; informes; otros ordenamientos; estrados.

- Universo: 1,829 enlaces, 1,780 archivos únicos (1,769 XLSX y 11 PDF).
- Método: **búsqueda de términos**, no lectura íntegra. Términos: gasoducto, ducto, gas natural, Huasteca, TransCanada, TGNH, TC Energ, transportadora, servidumbre, derecho de vía, Plancarte, Santuario, Yustis, Octopan.
- OCR (tesseract spa) a 4 PDF escaneados (124 páginas).
- Alcance temporal: el año asignado a cada enlace es aproximado (tomado del encabezado de la página). Con año 2021 o anterior hay unos 600 enlaces; casi todos son de 2021.

Resultado:
- **Empresa o ducto:** ninguna mención.
- "Gas natural": conversión de vehículos municipales y coincidencias ajenas. "Derecho de vía": una, en un anexo de modificación al Plan General de Obra 2021, referida a un derecho de vía concesionado, sin mención de la empresa ni de gas.
- Plancarte, Santuario, Yustis y Octopan aparecen en listas de obra, programas sociales y como apellidos. No se halló un registro que los ligue con la empresa.
- **Donaciones:** la fracción publica las que hace el municipio, no las que recibe.
- **Ingresos:** hay renglones "Ayudas sociales donativos", origen "Empresas", de $13,000 (trece mil pesos, 3T-2021) y $13,800 (trece mil ochocientos pesos, 4T-2021), pero son del **Parque Xochipilli**. No hay indicio de relación con el ducto. Sus hojas de detalle no se abrieron (`docs.google.com` bloqueado; por Drive piden inicio de sesión).
- **Actas de Ayuntamiento 2016-2018, licencias 2017-2019 y dictámenes de Desarrollo Urbano, Medio Ambiente o Protección Civil:** no hallados en estas secciones. Sigue en pie lo dicho en el informe 2.

Datos personales: varios archivos de programas de apoyos traen nombres y CURP de beneficiarios, incluidos menores. Tras la búsqueda se borraron 11 archivos con patrón de CURP (sus huellas quedan en el manifiesto). Pueden quedar nombres en otros archivos de la carpeta; conviene no copiarla al repositorio.

## 3. Poder Judicial federal
**No se leyó ningún acuerdo ni lista de acuerdos.** P-6841/2018 y ~601/2019 siguen [SIN VERIFICAR]; la búsqueda de "6841/2018" con el nombre de la empresa no devolvió resultados.

Pistas [SIN VERIFICAR] (extracto de buscador; ninguna página abierta):
| Expediente | Órgano según el extracto | Cautela | URL |
|---|---|---|---|
| Amparo 1602/2019 | "Juzgado Tercero de Distrito en..." (estado cortado) | El extracto muestra el nombre de la transportadora y el expediente en la misma edición del DOF (5-abr-2021, matutina); **no prueba que sea parte en ese juicio** ni que sea de Guanajuato | https://dof.gob.mx/nota_to_pdf.php?fecha=05/04/2021&edicion=MAT (403, bloqueado) |
| 1009/2023 | Juzgado Décimo de Distrito (estado no visible) | Posterior al periodo | https://www.poderjudicialvirtual.com/ (agregador; 403) |
| Amparo directo 5/2017 | "Juzgado Segundo de Distrito en Mate..." (cortado) | El extracto dice que lo promovió la transportadora; lugar no visible | mismo agregador (403) |
| Juicio agrario 339/2019 (edicto) | Tribunal Unitario Agrario, Distrito 10 | No consta relación con Celaya | https://issuu.com/damanecer/docs/marzo_17_de_2020 (no abierto) |

## 4. Bloqueos y siguientes pasos
- Permitir, si se quiere seguir: `dof.gob.mx` (edictos; prioridad). `docs.google.com` solo para hojas de detalle, de poco valor aquí. `www.poderjudicialvirtual.com` es agregador no oficial.
- Abrir a mano desde un navegador en México: transparencia.celaya.gob.mx y la consulta de listas de acuerdos del CJF (juzgados de Distrito en Celaya, 2018-2021).
- Pedir por transparencia (no se presentó nada): acta de Ayuntamiento de la factibilidad (2017), permiso de construcción de 2019 con número, condiciones y derechos pagados, y convenios o donativos de la empresa.
- "No hallado" no prueba inexistencia.
