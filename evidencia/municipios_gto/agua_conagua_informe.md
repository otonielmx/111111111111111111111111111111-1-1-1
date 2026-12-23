# CONAGUA y el gasoducto Tula–Villa de Reyes / ramal Salamanca (TGNH) — consulta del 23-dic-2026

## Resultado
No se obtuvo ningún título de concesión, asignación, permiso de descarga, permiso en zona federal, registro de calidad del agua ni sanción de CONAGUA a nombre de la empresa. **El REPDA y SINA no se pudieron consultar**: no se hizo ninguna búsqueda por titular. Esto no indica que no existan registros. Por lo mismo no hay número, fecha, acuífero, volumen, uso ni tipo que anotar.

## Lo que sí hay
- [PRENSA] Periódico Correo, 18-ene-2021: el director de Desarrollo Económico de Celaya dijo que faltaba "la autorización de la Comisión Nacional del Agua para trabajar sobre algunos cruces" y que "no han existido incidentes". Es una declaración de esa fecha; no dice si después se autorizaron. URL y extracto: agua_conagua/correo_2021-01-18_cita.txt
- [OFICIAL, tomado del informe previo contaminacion_agua_suelo_informe.md, no re-verificado hoy] El oficio ASEA/UGI/DGGTA/1302/2016 tabula cruces con autoridad CONAGUA (arroyos/cauces) y CONAGUA/Distrito de Riego. Conteo automático, verificar contra el PDF. Listar un cruce no equivale a un permiso otorgado.
- [EMPRESA, mismo informe] MIA 13HI2016G0024 p.109 y 639-640: agua para prueba hidrostática 236,907.112 (unidad ilegible); fuentes y puntos de descarga sin definir.

## Consultas hechas y respuesta
| Consulta | Respuesta | Evidencia |
|---|---|---|
| https://app.conagua.gob.mx/ConsultaRepda.aspx (curl, Playwright) | 403, Imperva/Incapsula "Access denied, Error 15" | repda_pw.html / .png |
| https://app.conagua.gob.mx/ConsultaRepda.aspx (Firecrawl scrape) | No se ejecutó: lo denegó el clasificador de modo automático ("Unauthorized Access"). No se insistió | — |
| https://sina.conagua.gob.mx/ (curl, Playwright) | 403, mismo bloqueo | sina_pw.html / .png |
| https://www.datos.gob.mx/ , /dataset?q=repda , /organization/conagua , /api/3/action/package_search (q=repda, derechos de agua, concesiones agua, permisos zona federal, calidad del agua) | 403 "Access Denied" del sitio | datos*.txt, ds_*.json |
| https://www.plataformadetransparencia.org.mx/ | 403, Cloudflare "you have been blocked" | pnt.txt |
| https://www.dof.gob.mx/ (curl, Playwright, Firecrawl) | Certificado no coincide con el nombre / 502. No se desactivó la verificación TLS | dof_pw.* |
| https://dof.gob.mx/ (sin www) | Bloqueado por la red de la sesión (CONNECT 403) | — |
| www.gob.mx/conagua, comunicados (Alexandria gob-mx, q="gasoducto" y q="Huasteca gas") | 0 resultados en ambas | respuesta de la herramienta |
| www.gob.mx/busqueda, site=conagua, razón social entre comillas | 200, pero sin resultados legibles (curl y Playwright): no concluyente | gob_q.html, gob_busq.txt |
| Búsqueda web (WebSearch y Firecrawl): razón social / TransCanada / TC Energía / TGNH + CONAGUA, concesión, descarga, zona federal, REPDA, sanción; site:gob.mx/conagua; filtro PDF | Ningún título, permiso ni sanción de CONAGUA a la empresa por este ducto | — |

Notas de descarte: la multa de Profepa/Conagua en el río Tula (2025) que aparece en la búsqueda es a otras industrias según lo visto en el extracto, sin mención de TGNH ni TC Energy. Las solicitudes de agua de TC Energía reportadas en 2024 (diariolostuxtlas.com) parecen ser de otro proyecto (Veracruz/Puerta al Sureste); solo se vio el extracto.

## Pendientes (URL exactas)
1. https://app.conagua.gob.mx/ConsultaRepda.aspx — consultar desde un navegador propio, por titular: "Transportadora de Gas Natural de la Huasteca" (con S. de R.L. y S.A. de C.V.), "TGNH", "TransCanada", "TC Energía".
2. https://sina.conagua.gob.mx/
3. DOF sin abrir (el buscador muestra el nombre de la empresa; no se sabe si se relaciona con CONAGUA):
   - https://www.dof.gob.mx/nota_to_pdf.php?fecha=16/08/2023&edicion=MAT
   - https://www.dof.gob.mx/nota_to_pdf.php?fecha=22/04/2020&edicion=MAT
   - https://dof.gob.mx/nota_detalle_popup.php?codigo=5410651
4. Solicitud de transparencia a CONAGUA (OC Lerma-Santiago-Pacífico, OC Golfo Norte y OC Aguas del Valle de México según tramo), 2016-2024: permisos de cruce y ocupación de zona federal; concesiones o usos provisionales de agua; permisos de descarga de pruebas hidrostáticas; inspecciones, denuncias y sanciones; a nombre de TGNH o sus contratistas.
