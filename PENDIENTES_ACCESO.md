# Lo que no se pudo abrir desde la sesión (para trabajo conjunto)

Corte: 23-dic-2026. Investigación TransCanada / TC Energía. Cada renglón dice qué falta, dónde está y qué se necesita de una persona. Al conseguir un archivo, subirlo a `evidencia/` y avisar: se le saca huella digital (SHA-256), texto y resumen.

## 1. Documentos localizados que no se pudieron bajar

| Documento | Dónde está | Por qué no se obtuvo | Qué hacer a mano |
|---|---|---|---|
| Contrato SE-DM-TUVR-003-2016, versión pública (1,018 pp.) | `https://www.proyectosmexico.gob.mx/wp-content/uploads/2020/01/Gasoducto-Tula-Villa-de-Reyes-Contrato.pdf` | Portal en migración; responde error 504 | Reintentar más adelante; o abrir `https://web.archive.org/web/*/proyectosmexico.gob.mx/wp-content/uploads/2020/01/Gasoducto-Tula-Villa-de-Reyes-Contrato.pdf` en navegador y bajar el PDF |
| Respuesta al folio SAIP-19-0472 de la CFE (13 contratos en versión pública y bases) | Plataforma Nacional de Transparencia, buscador de solicitudes | La plataforma rechaza acceso automatizado | Buscar el folio en la plataforma y bajar los anexos |
| 80 archivos de la tesorería de San Luis de la Paz | `https://www.tesoreriasanluisdelapaz.gob.mx/wp-content/uploads/` | El sitio muestra página de verificación a descargas automáticas | Bajarlos en navegador; la lista de pendientes está en el directorio de trabajo de la sesión y se puede regenerar |
| Seis notas de El Sol del Bajío sobre el conflicto de Celaya | oem.com.mx | El sitio rechaza acceso automatizado (403 propio) | Abrirlas en navegador y guardar en PDF |
| Actas de Villagrán 60 a 118 (incluye la aprobación del 3-may-2018, 7 votos contra 2) | Biblioteca de medios de villagrangto.wordpress.com | La biblioteca exige inicio de sesión; las actas no están enlazadas | Pedirlas al municipio o localizar enlace directo |
| Acta 95 en adelante de Celaya | www.celaya.gob.mx | Pide inicio de sesión | Abrir en navegador |
| Expedientes de juzgados federales (demanda de la empresa en Celaya; amparo citado como P-6841/2018, sin verificar) | Consulta de expedientes del Consejo de la Judicatura | Exige usuario o captcha | Consulta manual |

| Listas de tarifas máximas del permiso G/19897/TRA/2017 | Diario Oficial: 18-sep-2025 (nota 5768086), 16-ago-2023 y 22-feb-2019; enlazadas desde la página de la comisión de energía en www.gob.mx/cne | sidof.segob.gob.mx estaba bloqueado (informes posteriores del 23-dic sí lo leyeron: reintentar); www.dof.gob.mx con certificado que no corresponde | Abrirlas en navegador y guardar en PDF. Son tarifas máximas, no la del contrato |
| Boletín electrónico de la transportadora | www.tcmas.mx | Permitido, pero corta la conexión (502) | Abrir en navegador: tarifas, términos y condiciones |
| Testimonio del testigo social de la licitación LPSTGN-004-15 | portal.cfe.mx y www.tm.org.mx | El primero no conecta (502); el segundo, bloqueado | Bajar el PDF en navegador |

## 2. Sitios bloqueados por la red de la sesión

### Pendientes manuales (no se pueden abrir desde la sesión)
- **web.archive.org** — la herramienta de la sesión no permite añadirlo. Solo se puede permitir desde los ajustes del entorno (Acceso de red, Dominios permitidos) o consultarlo a mano.
- **104.209.210.233** (servidor de transparencia de la agencia ambiental) — bloqueado por la red; ahí están los oficios forestales (incluidos los que citan notarios) y una póliza a nombre de la transportadora (58842, sin verificar). Abrir a mano.

### Cortan la conexión a este servidor (abrir en navegador)
- salamanca.gob.mx, gaceta.salamanca.gob.mx, ptransparencia.salamanca.gob.mx
- gaceta.congresogto.gob.mx
- www.poderjudicial-gto.gob.mx
- inaeba.guanajuato.gob.mx, smaot.guanajuato.gob.mx, app.guanajuato.gob.mx, educafin.guanajuato.gob.mx
- Nota: en la revisión del 23-dic en un navegador de persona, gaceta.salamanca.gob.mx y gaceta.congresogto.gob.mx sí cargan.

### Responden 403
- portaldgi.guanajuato.gob.mx (página «Bloqueado» del propio sitio)
- aseg.gob.mx (y www.aseg.gob.mx, con página de verificación; no se elude)

### Otros sin permiso o sin revisar
- **Sin permiso registrado:** www.cfe.mx, app.cfe.mx, elfinanciero.com.mx, forbes.com.mx, expansion.mx, goo.gl, banxico.org.mx, www.cne.gob.mx, drive.cne.gob.mx, www.tm.org.mx, tcmas.mx (sin www), www.ienova.com.mx, www.lw.com, latinlawyer.com.
- **También sin permiso:** ran.gob.mx, periodico.hidalgo.gob.mx, legislacion.edomex.gob.mx.
- **Boletines judiciales agrarios 2017-2021:** www.tribunalesagrarios.gob.mx no envía su certificado intermedio. Ya hay procedimiento (bajar el intermedio del emisor y usar `--cacert`, sin desactivar TLS); revisar cobertura en evidencia/gto_tareas/12 y 13.
- **Nota:** la cifra de la oferta ganadora (336,791,032 dólares) proviene de prensa de dominios que estaban bloqueados; falta respaldo oficial.

## 3. Sitios permitidos que no responden

Sin respuesta en todos los intentos (puede ser bloqueo geográfico o caída):
transparenciasanjoseiturbide.com.mx, overpass-api.de, www.cre.gob.mx, www.atlasnacionalderiesgos.gob.mx, cuentapublica.celaya.gob.mx, www.asea.gob.mx, www.prodheg.org.mx, articulo7.net, numerocero.com.mx. (Salamanca, poderjudicial-gto e INAEBA: ver sección 2.)

Con respuesta de rechazo del propio sitio: www.gem.wiki (403), geocomunes.org (406).

## 4. Documentos que no están publicados en ningún sitio revisado

| Documento | Indicio de que existe |
|---|---|
| Convenio y "contrato de confidencialidad" de San José Iturbide con la empresa | Acta 5 del 13-nov-2018 y sesión del 22-ago-2019 |
| Actas de cabildo de San Luis de la Paz | El municipio no las publica |
| Actas de Celaya 2016-2018 (factibilidad, sep-2017) y permiso de ago-2019 | Prensa; el municipio no publica esos años |
| Actas 71 a 99 de Juventino Rosas (2018) | Solo constan los órdenes del día |
| Convenio, factura y alta en inventario del camión donado al estado (2021) | Boletín estatal del 5-nov-2021 |
| Constancia de construcción del centro digital de El Divisador (Salamanca) | Donación de terreno de 2017 en el Periódico Oficial |
| "Contrato previo" de San Luis de la Paz sobre reparación ecológica | Declaración de una funcionaria, 15-mar-2019 |
| Lista de contratos de servidumbre (41 en Villagrán, de los que el municipio tenía 30) | Acta 065 del 30-jun-2017 |
| Archivo SHAPE del trazo en Corregidora | Gaceta 19/2018 |
| Acta de fallo, ofertas perdedoras y presupuesto de la licitación de 2016 | Convocatoria LPSTGN-004-15 |
| Pagos de la CFE por el ducto de 2021 en adelante | Auditorías posteriores no localizadas |

## 5. Información testada (no se retira)

| Documento | Qué está testado | Vía legítima |
|---|---|---|
| Contrato CFE | Anexo 3 (tarifa, tablas de pago) y Anexo 14 (proposición económica) | Otras fuentes públicas; recurso de revisión contra la clasificación |
| Estudio de impacto ambiental 13HI2016G0024 | Tablas de coordenadas del ducto, ramal y cruces | Ya reconstruido en parte con oficios forestales y capa estatal |
| Oficio ASEA 1494/18 | Nombres de poseedores | No se buscan: son particulares |
| Resolutivo de impacto social y sentencia agraria 755/2025 | Montos, ejido, titulares | Actas de asamblea en el registro agrario; cuentas públicas |

## 6. En curso al corte

Dos agentes: tarifa (boletín de la transportadora y portal de la CFE) y Celaya (transparencia municipal y listas de acuerdos federales). Sus resultados pueden cerrar o ampliar renglones de esta lista.

## 7. Actualización 23-dic-2026 (tareas 36 a 45)

Cuando esta sección difiera de las secciones 1 a 3, vale esta por ser posterior. Lo anterior se conserva como registro.

### Solo abren desde la conexión del usuario (abrir en navegador)
- inaeba.guanajuato.gob.mx, portaldgi.guanajuato.gob.mx, smaot.guanajuato.gob.mx, app.guanajuato.gob.mx y educafin.guanajuato.gob.mx: dos pruebas con el mismo resultado desde la sesión el 23-dic-2026, a las 10:22 y 16:27 UTC.
- Poder Judicial de Guanajuato, Congreso del Estado y Salamanca: cortan la conexión a este servidor (en la tarea 36, www.poderjudicial-gto.gob.mx volvió a reiniciar la conexión).

### Ya resuelto
- **Apaseo el Alto:** el sitio oficial abre en https://apaseoelaltogto.gob.mx/. apaseoelalto.gob.mx y www responden 502. Se revisaron 443 actas, permisos, inventario y cuenta pública (tareas 42 y 43). Con esto deja de estar sin revisar el inventario que la tarea 41 marcó como inaccesible.
- **OCR:** cuenta pública de Celaya (salvo un PDF dañado), PDF sin texto del sitio anterior de Villagrán y actas ilegibles de los Apaseos (tareas 43 a 45).

### Villagrán
- **Sitio anterior (villagrangto.wordpress.com) agotado:** OCR de los PDF sin texto terminado (735 documentos distintos, 2,224 páginas); no apareció acta, licencia ni convenio del gasoducto (tarea 44). Quedan tablas diminutas que en la práctica no se leyeron.
- **Sigue pendiente:** el sitio vigente municipiovillagran.gob.mx (las tareas 40 a 45 no reportan haber revisado ahí las actas) y las actas 81 a 118, con el municipio o el Archivo General del Estado. El Periódico Oficial solo cita las 87, 88, 090, 095, 096, 098 y 101 (tarea 40).

### Pendientes nuevos para trabajo manual

| Qué falta | Dónde | Motivo |
|---|---|---|
| Acta XXII de Apaseo el Alto (31-jul-2025) | gaceta municipal (Google Drive) | pide inicio de sesión |
| Actas LX (15-feb-2024), IV 2 de 2 (11-nov-2021) y VII 2 de 2 (27-dic-2021) de Apaseo el Alto | gaceta municipal | error 404 |
| Documentos de PC-055, PC-069, PC-73 y refrendo 30/2019 | apaseoelaltogto.gob.mx/cloud | error 500 |
| Convenio, entrega y alta en inventario de la ambulancia, sillas y andaderas de TGNH | Municipio de Apaseo el Alto | no localizados (tareas 42 y 43) |
| Actas 066 y 071 de Apaseo el Grande | apaseoelgrande.gob.mx | el archivo publicado está truncado |
| 2018/05/022-2017.pdf | cuentapublica.celaya.gob.mx | PDF dañado |
| Si la empresa comparece o pagó la publicación en C518/2021, C862/2021, C617/2022 y C555/2022 | juzgados civiles de San Luis de la Paz y San José Iturbide | el edicto no la menciona |
| Inventarios de San José Iturbide (2023-2026) y Juventino Rosas (2026 y bajas 2021) | sitios municipales | página de verificación; no se elude |
| Inventarios de Pedro Escobedo y Huimilpan; inventarios de El Marqués 2019-2022 | sitios municipales | 403 del proxy (Pedro Escobedo, Huimilpan); no localizados (El Marqués) |
| Matriz inmediata, escrituras y consejo de las sociedades del grupo | Registro Público de Comercio (SIGER) | pide cuenta; host probado bloqueado |
| Sanciones y listas | api.opensanctions.org | exige clave; no consultado |

## 8. Estado al cierre del 23-dic-2026

Tomado del expediente y de los apartados de límites y hosts de `evidencia/gto_tareas/`. No se hicieron pruebas nuevas al escribir esta sección. Las vías son sugerencias; no se envió ninguna solicitud.

### Sigue bloqueado

| Qué | Motivo | Vía |
|---|---|---|
| Sitios de Salamanca (salamanca, gaceta, ptransparencia) | no abren / cortan la conexión | solo desde México |
| Poder Judicial de Guanajuato y gaceta del Congreso | cortan la conexión | solo desde México |
| inaeba, portaldgi, smaot, app, educafin, datos, portalsocial, informacionpublica (.guanajuato.gob.mx) | no responden desde la sesión | solo desde México |
| INDAABIN, tcmas | no accesibles desde la sesión | solo desde México |
| web.archive.org, 104.209.210.233, informe.asf, drive.cre, sedatu, transparencia.asea, conafor/cnf, inah, secure.globalsign.com (necesario para cnbv) | el proxy los rechaza (403) | permitir en la red o consulta manual |
| app.semarnat.gob.mx | 403 | consulta manual |
| San Diego de la Unión (sdu.gob.mx) | 502 | consulta manual; solicitud |
| Sitios de Huimilpan y Pedro Escobedo | 403 del proxy | permitir en la red |
| aseg.gob.mx, sji.gob.mx, juventinorosas.gob.mx, portada de apaseoelaltogto, tesorería de San Luis de la Paz, transparencia.elmarques, sec.gov | página de verificación en alguna consulta; no se elude (parte del contenido sí se leyó) | consulta manual |
| datos.gob.mx/repodatos, datos.ran, phina.ran, oem.com.mx | 403 | consulta manual |
| zonafranca.mx | robots.txt lo excluye | solo lectura manual por una persona |
| transparencia.celaya, cnbv, cfe.gob.mx, dof (www) | falla TLS (no se desactivó la verificación) | consulta manual |
| gaceta.semarnat.gob.mx | 502 | reintentar |
| Firecrawl | créditos agotados (renuevan 24-dic-2026, 00:44 UTC) | reintentar |

### Documentos que faltan (no son problema de red)

| Qué | Motivo |
|---|---|
| Estrados del TUA 11: 1660/2017 y 601/2017 | enlaces 404 |
| Cuenta pública estatal del camión de 2021 y de las becas | no localizada |
| Acta de la 50a sesión ordinaria de Salamanca (6-oct-2023) y convenio del camino El Divisador | no obtenidos |
| Actas de Villagrán 81 a 118, incluida la aprobación de 2018 | no localizadas en el sitio anterior ni en el vigente |
| Actas de San Luis de la Paz y de San Diego de la Unión (2016-2021) | no publicadas |

### Cambios respecto de la sección 7 y de informes anteriores

- El sitio vigente de Villagrán ya se revisó (tarea 48): la sección de actas está vacía y no hay menciones en lo descargado.
- Se resolvieron: sga-tsa (bloqueado en la tarea 12; leído en las 54 y 58), doctransp.tribunalesagrarios (bloqueado en la 54; permitido y leído en la 58), boletin-gestor.cenagas y base.energia (bloqueados en la 49; abiertos en la 57; base.energia no tiene índice).


**Nota del 24-dic-2026:** ya están en mano, y no deben contarse como pendientes, el testimonio del testigo social de la licitación LPSTGN-003/15 y las listas de tarifas de 2019, 2020, 2023 y 2025 (Tarea 55). Donde este archivo diga LPSTGN-004-15, léase LPSTGN-003/15.
