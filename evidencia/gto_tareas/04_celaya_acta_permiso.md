# Celaya: acta de factibilidad, permiso, pagos, fianza, licencias y trazo (ramal Salamanca, TGNH)
Cuarta pasada. Corte: 23-dic-2026. Complementa `celaya_informe.md` y `celaya_conflicto_informe*.md`; no repite lo que ya consta. Descargas en `gto35/c04/`.

**Resultado:** ni el acta de 2017 ni el permiso de 2019 aparecen en lo que se pudo abrir. Se abrió por primera vez la cuenta pública municipal y se amplió la revisión de gacetas, actas y licencias. No se halló mención de la empresa ni del gasoducto en ningún documento municipal revisado.

## 1. Hallazgos
| Fecha | Hecho | Quién (cargo) | Monto | Fuente | Etiqueta |
|---|---|---|---|---|---|
| jun-2016 a mar-2020 | Actas del Ayuntamiento citan oficios firmados como Director General de Desarrollo Urbano (19-jun-2016, mar-2017, may a sep-2019, mar-2020). Ocupaba el cargo hacia ago-2019, fecha aproximada del permiso según prensa. **No prueba que él firmara el permiso** | Arq. Luis Gustavo Báez Vega | - | Actas 30, 32, 40, 41/2019 y 45, 48/2020, p. ej. https://drive.google.com/uc?export=download&id=1REkawP8E7FGMhYODGE6sG__GAEEBzavg (40/2019) y https://drive.google.com/uc?export=download&id=1vDH3AZCXK70aFC6tNPqCYJEL9__Sld8u (41/2019); página no anotada | [OFICIAL] leído (búsqueda de la frase en texto/OCR) |
| 2019-2026 | Gacetas y publicaciones enlazadas en "Gaceta Municipal" (incluye ediciones hasta 2026): sin "gasoducto", "Huasteca", "TransCanada" ni "ducto de gas" | - | - | https://www.celaya.gob.mx/unidad-transparencia/gaceta-municipal/ | [OFICIAL] búsqueda de términos; escaneadas con OCR |
| 2017-2025 | Hojas de licencias de uso de suelo y de construcción publicadas (construcción 2021, 2022, 2023 y 2025; uso de suelo, entre ellas 2017-2018): ninguna a nombre de la transportadora ni con "gasoducto" o "servidumbre" | - | - | https://www.celaya.gob.mx/unidad-transparencia/obligaciones/fraccion-1f-planes-de-desarrollo-urbano-licencias-de-construccion-licencias-de-uso-y-construccion/ (construcción 2025: id que empieza `1wk_xH`, lista en `c04/gd/ids.tsv`) | [OFICIAL] búsqueda de términos |
| 2016-2023 | Cuenta pública municipal: 1,566 PDF y 26 XLSX de 2016 en adelante; de los PDF, unos 295 con texto. Sin mención de la empresa ni del gasoducto, ni como pagadora de derechos, donante o tercero | - | - | https://cuentapublica.celaya.gob.mx/ | [OFICIAL] búsqueda de términos; 1,270 escaneados sin revisar (ver abajo) |

Sobre pagos (c): no se localizó ningún registro que identifique un pago de la transportadora. Que las cuentas no la nombren no dice si pagó o no: los totales de derechos no identifican al contribuyente (no se atribuye ninguna cifra).

## 2. Periódico Oficial (buscador de edictos y avisos, por texto del "asunto")
No busca en el texto completo de las ediciones ni, hasta donde se vio, en acuerdos de Ayuntamiento. Términos: Huasteca, TGNH, TransCanada, ducto, gas natural, Plancarte, Santuario. **Nada de Celaya sobre este ducto.**

Fuera de Celaya, para quien lleve SJI y San Luis de la Paz (no constaban en el repositorio al buscar los expedientes C0518/2021 y C0862/2021): el índice muestra "Transportadora de Gas Natural de la Huasteca" como asunto en:
- PO 32 y 33, 1ra parte, 14 y 15-feb-2023: San Luis de la Paz C0518/2021 (información testimonial ad perpetuam), C0862/2021 y C0617/2022 (intestamentarios); San José Iturbide C0555/2022 (intestamentario).
- PO 27 y 28, 1ra parte, 8 y 9-feb-2022: San Luis de la Paz C0862/2021.

[OFICIAL, solo índice del buscador] No se leyó el texto de los edictos; **no se sabe qué papel tiene la empresa** en esos juicios. API: https://backperiodico.guanajuato.gob.mx/api/Edictos/BuscarEdictoPaginado/null/null/null/null/null/null/null/HUASTECA/1/50

## 3. Trazo KP 63-73 (sin datos nuevos de autoridad)
- Comunidades en prensa (ya constaban): Plancarte, Tenería del Santuario, San Luis Rey, La Trinidad.
- Ejidos de Celaya en la capa del repositorio `mapas/ejidos/ejidos_ramal_capa8.csv` (todo el municipio, no solo KP 63-73; cruce o cercanía según capas, no acredita afectación): Molina, Moralitos, Plancarte, Plancarte Segregación San Miguel Octopan, Roque, Roque II, San Cayetano, San Isidro de Elguera, San José de Guanajuato, San Miguel Octopan y Anexos, Santa Rita, Tenería del Santuario, Yustis.
- Duda: el km 65+601 de INAH (Cuicillos Cuates, Apaseo el Grande) cae en el intervalo que el repositorio llama "conflicto de Celaya (KP 63-73)"; conviene revisar el kilometraje o el límite municipal.

## No se pudo establecer
- (a) Acta de factibilidad de 2017: fecha, votación y firmantes. La página de actas solo enlaza 2019-2023; la de cuenta pública no las sustituye.
- (b) Permiso o licencia de 2019: número, fecha, firmante, condiciones.
- (c) Pago de derechos por la transportadora.
- (d) Póliza de responsabilidad civil: aseguradora, monto y vigencia. Sin rastro.
- (e) Licencias o regularizaciones posteriores de la empresa: ninguna en lo publicado. No hay hoja de licencias 2019, ni se vio 2024 o 2026.

## Cobertura y límites
- Gacetas/actas/licencias: 208 archivos de Drive enlazados en cuatro páginas, más 165 enlazados dentro de sus hojas. De ellos, unos 10 piden inicio de sesión (no se intentó entrar) y 12 dan 404.
- Actas: lo abierto es sobre todo 2019-2020 (ya revisado antes) y algunas de 2022. No hubo lectura íntegra.
- OCR incompleto por carga de la máquina: 4 actas de 2019 quedaron a medias y 2 documentos sin OCR (`c04/gd2`); las actas 019-030 ya se habían revisado con OCR en la segunda pasada.
- Cuenta pública: 1,270 PDF sin capa de texto **no** se revisaron con OCR. Por su nombre de archivo son sobre todo contratos y actas de entrega de obra; ninguno por su nombre o título es de ingresos, notas o donativos.
- JUMAPA y celaya.gob.mx (buscador WordPress): sin resultados sobre gasoducto o TransCanada; la única entrada con "Huasteca" en celaya.gob.mx es de música (2025).
- Datos personales: las descargas pueden traer nombres y datos de particulares (la búsqueda de patrón CURP en los textos y hojas no halló ninguno; los escaneados no se comprobaron). No copiar `c04/` al repositorio.

## Hosts y accesos
- transparencia.celaya.gob.mx: está permitido, pero la conexión se reinicia en el saludo TLS. Sin abrir.
- cuentapublica.celaya.gob.mx: el servidor no envía su certificado intermedio. Se bajó de cacerts.digicert.com (emisor) y se verificó con `--cacert`; no se desactivó la verificación.
- celaya.gob.mx sin "www" y cacerts.geotrust.com: 403 del proxy.

## Consultas que requieren trabajo manual
- Desde un navegador en México: transparencia.celaya.gob.mx.
- Archivo del Ayuntamiento / Secretaría: actas de ene a sep-2017 (factibilidad, antes del 11-sep-2017).
- Dirección General de Desarrollo Urbano: expediente del permiso de 2019 (número, firmante, recibo de derechos, póliza).
