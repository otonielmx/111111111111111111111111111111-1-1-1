# TUVR (contrato CFE SE-DM-TUVR-003-2016): tarifa y oferta económica, informe 2

Fecha: 2026-12-23 (UTC). Complementa a `Contrato_TUVR_tarifa_oferta_informe.md`. No se leyó texto testado.

**Resultado:** sigue sin conocerse la tarifa convencional del contrato con la CFE (Anexo 3) ni la oferta económica (Anexo 14). Lo nuevo es la ubicación oficial de las tarifas MÁXIMAS publicadas, que no son las del contrato y que no se abrieron porque están en dominios bloqueados.

## 1. Los dos sitios permitidos: no se pudo leer ninguno
| Sitio | Resultado (varios intentos con curl y Playwright) |
|---|---|
| https://www.tcmas.mx (incluida /sistemasdegasoducto/TUX_VDR) | curl: "Recv failure: Connection reset by peer"; proxy: ws_closed_mid_exchange; Playwright: 502 "upstream request failed" |
| https://portal.cfe.mx (incluido .../Testigos_social/LPSTGN-004-15.pdf) | 502 en CONNECT, "connect_unreachable": el host está permitido, pero el proxy no logró conectar |

No son rechazos por política, ni fallas de certificado: por eso no se usó Firecrawl para abrirlos. Último intento: 2026-12-23, hacia las 07:46 UTC o poco después. Las carpetas `tcmas/` y `cfe_portal/` quedan vacías.

`tcmas.mx` sin "www" sí está rechazado (403). El sitio de la empresa enlaza además `https://seguro.tcmas.mx/login`, que pide usuario: no se visitó.

## 2. Hallazgo principal: dónde están las tarifas máximas publicadas
[OFICIAL] Página de la Comisión Nacional de Energía, fechada 28 de agosto de 2025, leída completa (texto principal):
- URL: https://www.gob.mx/cne/articulos/transportadora-de-gas-natural-de-la-huasteca-s-de-r-l-de-c-v-tuxpan-tula-villa-de-reyes
- Archivo: `gobmx/cne_tt_vdr.html` (HTML, sin página)
- **Permiso: G/19897/TRA/2017** (diecinueve mil ochocientos noventa y siete, año dos mil diecisiete).
- Cita: "Lista de tarifas máximas vigentes para Transportadora de Gas Natural de la Huasteca [...] número G/19897/TRA/2017 ubicada en Tuxpan - Tula - Villa de Reyes."
- Cita: "expresada en pesos de julio de 2024, misma que fue aprobada mediante el oficio número F00.07.UH/11097/2025."
- Publicaciones enlazadas, **no abiertas**:
  - Vigente, DOF 18-sep-2025: https://sidof.segob.gob.mx/notas/5768086
  - Histórico, DOF 16-ago-2023: https://sidof.segob.gob.mx/notas/5698724
  - Histórico, DOF 22-feb-2019: http://dof.gob.mx/nota_detalle.php?codigo=5550975&fecha=22/02/2019

Estas son **tarifas máximas reguladas**. La tarifa del contrato con la CFE es convencional (ASF 502-DE, CP 2018, p. 70, según el informe 1). No se ha visto si las listas desglosan el trayecto Tula–Villa de Reyes por conceptos comparables con el Anexo 3.

**Aviso:** los resultados del buscador mostraron extractos de páginas de dof.gob.mx sobre este permiso, con cifras. No se usan ni se reproducen aquí, por provenir de un dominio bloqueado.

## 3. Temporada abierta de 2017 (leída)
[EMPRESA] "Procedimiento de Asignación de Capacidad mediante Temporada Abierta", TGNH.
- URL: https://www.tcenergia.com/siteassets/es-mx/noticias/bases-y-lineamientos-de-la-temporada-abierta-tula-villa-de-reyes.pdf
- Archivo: `tc2/bases_TA_TUVR.pdf`, 23 páginas. Leídas las primeras 800 líneas del texto extraído (cuerpo y Anexos 1 a 3); el Anexo 4 (extracto de la directiva tarifaria) solo por búsqueda de términos.
- **No contiene ninguna cifra de tarifa.** Cita: "Las tarifas [...] se calcularán conforme a la Directiva [...] DIR-GAS-001-2007" (p. 3).

| Dato | Valor | Cita | Página PDF |
|---|---|---|---|
| Capacidad total aproximada (convocatoria 11-ene-2017) | 900 (novecientos) millones de pies cúbicos al día | "900 millones de pies cúbicos al día (MMPCD)" | 2 |
| Troncal | aprox. 300 (trescientos) km, 36 (treinta y seis) pulgadas | "troncal de aproximadamente 300 km" | 2 |
| Ramal | aprox. 110 (ciento diez) km, 24 (veinticuatro) pulgadas | "ramal de aproximadamente 110 km" | 2 |
| Inicio comercial estimado | 31 (treinta y uno) de enero de 2018 | "31 de enero de 2018" | 2 y 6 |
| Garantía de seriedad | $50,000.00 (cincuenta mil) pesos M.N. | "cincuenta mil pesos 00/100 M.N." | 3 |

Salamanca figura entre los municipios de la ruta (p. 1). Las bases no separan tarifas por zona ni por ramal.

## 4. Inicio de operación y capacidad por tramo
[EMPRESA] Informes anuales de TC Energy (https://www.tcenergy.com/investors/reports-and-filings/; PDF en `dl2/`). Leídos por búsqueda de términos.

| Tramo | Dato | Cita | Informe, página PDF |
|---|---|---|---|
| Norte | servicio comercial en el 3er trimestre de 2022 | "We placed the north section of Villa de Reyes [...] in service in third quarter 2022" | 2022, p. 45 |
| Lateral | servicio comercial en el 3er trimestre de 2023 (agosto) | "lateral section [...] placed in commercial service in third quarter 2023" | 2023, p. 37; "August 2023": 2025, p. 70 |
| Sur, 110 (ciento diez) km | sin fecha de servicio ("—") | "Villa de Reyes – South section" | 2025, p. 33 y 42 |
| Sur, costo estimado | US$0.4 (cero punto cuatro) miles de millones de dólares | fila "Villa de Reyes – South section [...] US 0.4 US 0.3" | 2025, p. 33 |
| Norte y lateral | 316 (trescientos dieciséis) km | "Villa de Reyes – North and Lateral 316 km" | 2025, p. 42 |

En la fila del tramo sur, US$0.3 (cero punto tres) miles de millones es la segunda columna; su encabezado no se revisó (presumiblemente valor en libros).

[EMPRESA] Páginas web actuales: "886 million cubic feet per day capacity" (ochocientos ochenta y seis millones de pies cúbicos diarios) y "more than 420 km" (más de cuatrocientos veinte), sin fecha de vigencia: https://www.tcenergy.com/operations/natural-gas/villa-de-reyes-pipeline-project/ . Difiere de los 900 MMPCD de 2017 y de los 316 km + 110 km de los informes.

## 5. Oferta económica
Nada nuevo. No se leyó testimonio, acta de fallo, apertura ni aclaraciones. Se releyó el apartado "c) Propuestas económicas" de ASF 502-DE (CP 2018): confirma que la CFE entregó a la ASF proposiciones económicas y que se cotejaron actas de apertura y de fallo, pero **no publica montos** en lo leído. Ese apartado dice que los testimonios están en el portal de Transparencia Mexicana (nota 57), incluido Tula–Villa de Reyes; `www.tm.org.mx` consta bloqueado en el informe 1 y no se reintentó.

El número de licitación sigue en discrepancia (003/15 en el texto del estudio de CFEnergía y en actas; 004-15 en el nombre del archivo del testigo social).

## 6. Dominios bloqueados en esta ronda (403), no rodeados
`tcmas.mx` (sin www), `drive.cne.gob.mx`, `www.cne.gob.mx`, `legislacion.edomex.gob.mx`. Se hizo una sola petición a cada uno. `dof.gob.mx` y `sidof.segob.gob.mx` no se pidieron (constan bloqueados).

**Qué autorizar, en orden:** 1) `sidof.segob.gob.mx` y `dof.gob.mx` (las tres listas de tarifas máximas); 2) `drive.cne.gob.mx` (permiso y resoluciones; no confirmado que tenga las de este permiso); 3) `www.tm.org.mx` (testimonio). `tcmas.mx` y `portal.cfe.mx` ya están permitidos, pero no conectan desde aquí: una persona puede abrirlos en su navegador y subir los PDF.

## 7. Archivos (SHA-256)
- `/tmp/claude-0/s/835588926057/scratchpad/contrato_tuvr/gobmx/cne_tt_vdr.html`: 3f6c00aed06c6ff9e1ed859c3e1f58c14328b37bdc840b49ae32d9c4c56acf84
- `/tmp/claude-0/s/835588926057/scratchpad/contrato_tuvr/gobmx/483a3fff.html`: b2bc61b18e84ba48574b60817704e6ae0bcaa8a399c6b7b996ae7d9dcf676fd3
- `/tmp/claude-0/s/835588926057/scratchpad/contrato_tuvr/tc2/bases_TA_TUVR.pdf`: 40df53101bb54368dfa4203649a2e0bd37ad4ec1bc79536e82a78d96d803e99d
- `/tmp/claude-0/s/835588926057/scratchpad/contrato_tuvr/tc2/647acb13.html`: e43dbc3dd3e51d0850ad9618944d2a3e91e9110cc52e0d742fe1dec3843501a5
- `/tmp/claude-0/s/835588926057/scratchpad/contrato_tuvr/tc2/tamazunchale-naranjos-el-sauz-lista-de-tarifas-maximas.pdf`: 645cd24fe7a7ab3200f1c4649e9d82d3df08883d4a124d2489aacb33b4ed0431
- `/tmp/claude-0/s/835588926057/scratchpad/contrato_tuvr/tc2/villa-de-reyes-pipeline-project.html`: f88d1a9b2c0a23c70d14f11ac1ed7f7af565c05672157534fa4c915a98d17efd
- `/tmp/claude-0/s/835588926057/scratchpad/contrato_tuvr/dl2/a2022.pdf`: 64c088aa4975d3b4bca4fc9cb27028be2b1344090ac70151673506f9a4535f3d
- `/tmp/claude-0/s/835588926057/scratchpad/contrato_tuvr/dl2/a2023.pdf`: 4f48a1a34be5842d81bc8f3cce2c78e46d1ad8038087c391a0f221624f7a8e3d
- `/tmp/claude-0/s/835588926057/scratchpad/contrato_tuvr/dl2/a2025.pdf`: 726387fae47c1a26b03e26bd3db37f9a4222d7c800a0c71360c848ef4ed085f3

`gobmx/483a3fff.html` es el índice de listas de tarifas de la CNE (revisado solo para hallar el enlace). `647acb13.html` es la página del sistema en tcenergia.com. El PDF de Tamazunchale es de otro permiso (G/160/TRA/2004): NO es la tarifa de este ducto.
