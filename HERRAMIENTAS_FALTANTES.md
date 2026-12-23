# Herramientas faltantes: investigación TC Energy (corte 23-dic-2026)

No se instaló, conectó ni configuró nada. No se ejecutó ningún proveedor del catálogo (solo se leyeron contratos). Sí se hicieron búsquedas y lecturas con Firecrawl (consumen créditos).

Marcas: **[A]** abrí la fuente o leí el contrato. **[E]** solo extracto de búsqueda. **[C]** conocimiento propio, sin verificar hoy.

Advertencia: WebFetch no resolvió `plataformadigital.guanajuato.gob.mx` ni `www.plataformadigitalnacional.org` (fuera de la lista de la sesión). Después pedí ambas con Firecrawl (lee desde sus servidores): la segunda abrió, la primera falló. Si la regla de no rodear bloqueos cubre ese caso, conviene permitir los dominios o no usar Firecrawl para ellos.

## A) Ya lo tenemos y no lo estamos aprovechando

| Herramienta | Freno | Cómo usarla |
|---|---|---|
| `comprasmx-buengobierno-gob-mx` (catálogo) [A] | 4 | `search_procedures` por palabra, dependencia o fechas; `get_procedure` da adjudicaciones, proveedor y montos. Los archivos piden captcha: no se bajan. |
| `dof-gob-mx` `legislation/get_notice` [A contrato] | 4, 5 | Pedir por código las notas de tarifas pendientes (p. ej. 5768086), que `sidof.segob.gob.mx` no deja abrir. No probado. |
| `web-archive-org` `captures/history` y `content` [A contrato] | 5 | Historial y texto de capturas HTML. No lee PDF, máximo 2 MiB, no ejecuta JavaScript. Ver advertencia sobre bloqueos. |
| `archive-org` `search_text` [A contrato] | 5 | Texto completo de libros y publicaciones escaneadas. |
| `gob-mx` `list_archive` [A contrato] | 4, 5 | Boletines y documentos por dependencia y fecha. |
| `money-tmx-com` `equities/filings` [A contrato] | 6 | Informes SEDAR+ de TC Energy (símbolo TRP) con enlace al PDF. |
| `sec-gov` `filings/search`, `filings` [A contrato] | 6 | Búsqueda de texto completo en SEC: filiales, contratos, litigios. |
| `gleif-org` [A contrato] | 6 | Matriz y filiales declaradas por LEI. No es registro de beneficiario final. |
| `opensanctions-org` [A contrato] | 6 | Personas y empresas contra sanciones, PEP e inhabilitados. |
| `opencorporates-com` [A contrato] | 6 | Ficha y actos por jurisdicción y número. No busca por nombre. |
| `courtlistener-com` [A contrato] | 3, 6 | Litigios federales de EE. UU. (no de México). |
| `importyeti-com` [A contrato] | 6 | Solo importaciones marítimas a EE. UU. Poco útil para tubería que entra a México. |
| `earth-search-aws-element84-com` [A contrato] | 8 | Escenas Sentinel-2 y recortes PNG por polígono. 10 m por píxel: puede mostrar desmonte del derecho de vía, no un tubo. |
| Skill `foreign-supplier-ownership-and-sanctions-screen` [E] | 6 | Flujo GLEIF + sanciones + tribunales. |
| Google Drive `create_file` [A esquema] | 7 | `base64Content` acepta referencia `sha256:<hash>:<ruta>`: el PDF sube sin pasar por el modelo. Límite de tamaño no verificado. Probar con un archivo. |
| Artefactos `publish_files` [A esquema] | 7, 8 | 32 MiB por archivo y 64 MiB por llamada; privado por defecto. 135 MB caben en varias llamadas. |
| GitHub (repo actual) | 7 | El usuario puede bajar el ZIP desde el teléfono. Límite de 100 MB por archivo [C]. |
| Calcu_mx `actualizar_por_inflacion` [A nombre e instrucciones] | 4 | Llevar montos en pesos de distintos años a pesos constantes (INPC). |
| Ya instalado: tesseract con `spa`, pdftotext, pdfimages, pdfsig, pdfplumber, pypdf, pypdfium2, pandas, shapely, openpyxl [A] | 9, 10 | `pdfsig` verifica firmas; `pdfimages -list` muestra capas escaneadas. |

## B) Se puede añadir (por impacto)

| # | Nombre | Freno | Tipo | Costo / cuenta | Qué hace el usuario | Riesgo o límite | Enlace |
|---|---|---|---|---|---|---|---|
| 1 | Wayback Machine directa | 5 | Dominio | Libre | Ajustes del entorno, Acceso de red, Dominios permitidos: `web.archive.org` (la sesión no puede añadirlo, según PENDIENTES_ACCESO.md) | Solo lo que se capturó; no usar para saltar muros de pago | https://web.archive.org |
| 2 | PSM (Publicaciones de Sociedades Mercantiles) | 2 | Dominio | Consulta pública [A]; publicar pide e.firma | Permitir `psm.economia.gob.mx` | No toda sociedad publica. Tiene apartado de estructura accionaria | https://psm.economia.gob.mx/PSM/ |
| 3 | PDN, declaraciones (S1) | 1 | Dominio; "Descarga todos los datos (JSON)" [A] | Libre | Permitir `www.plataformadigitalnacional.org` | No verifiqué qué entes de Gto y Qro están cargados ni el host de la descarga. Versiones públicas; términos exigen citar sistema, fecha y liga [A] | https://www.plataformadigitalnacional.org/declaraciones |
| 4 | Plataforma Digital de Guanajuato | 1 | Dominio | Libre [E] | Permitir `plataformadigital.guanajuato.gob.mx` | No pude abrirla. Hay buscador según extracto | https://plataformadigital.guanajuato.gob.mx/Declaraciones |
| 5 | Paquete PDF/forense: `qpdf`, `mupdf-tools`, `libimage-exiftool-perl`, `ocrmypdf`, `ghostscript` (apt); `pymupdf`, `pyhanko`, `camelot-py` (pip) | 9 | Paquetes locales, disponibles en apt o pip [A] | Gratis | Autorizar la instalación; para que persista, script de arranque del entorno | Metadatos no prueban autoría. Revisar testados solo para saber que existen: no recuperar texto tachado. PyMuPDF es AGPL [C] | https://ocrmypdf.readthedocs.io |
| 6 | Grafos y homónimos: `networkx`, `pyvis`, `rapidfuzz`, `splink` | 10 | pip [A] | Gratis | Autorizar | Un parecido de nombre no es identidad: exigir segundo dato. No perfilar particulares | https://github.com/moj-analytical-services/splink |
| 7 | CompraNet/ComprasMX en bloque | 4 | Datos abiertos | Libre | Permitir `upcp-compranet.buengobierno.gob.mx` (403 del proxy hoy [A]) y `repodatos.atdt.gob.mx` | ComprasMX lista contratos 2020-2026, CompraNet 5 y 3.0, y expedientes 2010-2026 [A]; datos.gob.mx tiene histórico 2010-2022 [A]. La CFE contrata en buena parte fuera de CompraNet [C] | https://comprasmx.buengobierno.gob.mx/datos-abiertos |
| 8 | OpenSanctions, clave gratuita para periodistas | 6, 10 | API | Cuenta; gratis a periodistas previa verificación [A]; datos CC BY-NC | Crear cuenta con correo del medio y pedir clave | No comercial. El catálogo ya cubre búsquedas sueltas | https://www.opensanctions.org/docs/commercial/exemption/ |
| 9 | OCCRP Aleph Pro | 6, 10 | Plataforma | Solicitud; gratis para periodismo sin fines de lucro [E] | Pedir acceso | Criterios de admisión; API para la sesión no verificada | https://data.occrp.org |
| 10 | ICIJ Offshore Leaks (CSV o API de conciliación) | 6 | Datos abiertos | Libre [E], ODbL y CC BY-SA | Permitir `offshoreleaks.icij.org` | Aparecer no implica ilícito | https://offshoreleaks.icij.org/pages/database |
| 11 | Calc. espacial: `geopandas`, `gdal-bin` | 8 | pip/apt [A] | Gratis | Autorizar | Ninguno relevante | https://geopandas.org |
| 12 | Copernicus Browser | 8 | Cuenta | Gratis con cuota [E] | Crear cuenta | Misma resolución de 10 m | https://dataspace.copernicus.eu |
| 13 | RAN datos abiertos y PHINA | 2 | Dominio | Libre [E] | Permitir `datos.ran.gob.mx`, `phina.ran.gob.mx` | PHINA es informativo, no constancia [E]. Firecrawl no pudo abrir datos.ran; no hallé servidumbres ahí | https://datos.ran.gob.mx/conjuntoDatosPublico.php |
| 14 | CJF, sentencias en versión pública | 3 | Dominio / navegador | Libre; el formulario por órgano y expediente abre sin usuario [A] | Dar circuito, órgano, tipo y número (p. ej. el amparo citado como 6841/2018). Permitir `sise.cjf.gob.mx` | Si aparece captcha, pasa a manual. Un aviso del portal del PJF (AG 6/2026) no reconoce servicios externos de consulta [E]: revisar antes de automatizar | https://sise.cjf.gob.mx/consultasvp/default.aspx |
| 15 | QuiénEsQuién.wiki API (PODER) | 4, 10 | API abierta | Libre [E] | Permitir `api.quienesquien.wiki` | Vigencia en 2026 sin confirmar; la versión vieja está obsoleta [E] | https://quienesquienapi.readthedocs.io |
| 16 | Registro UBO de Países Bajos (KVK) | 6 | Cuenta con interés legítimo | Según extracto, abierto a periodistas desde el 10-dic-2026; extracto cerca de 3.10 EUR [E] | Acreditarse como periodista ante KVK | Fuentes en conflicto; confirmar en kvk.nl. Datos limitados y de uso restringido | https://www.kvk.nl |
| 17 | MEGA desde la sesión | 7 | No recomendado | Requiere credenciales en el entorno (texto plano) | Mejor: bajar de Drive o GitHub y subir a MEGA desde el teléfono | MEGA usa hosts de subida variables, no encajan en una lista exacta [C]. Zapier no ofrece MEGA (la búsqueda solo dio apps con nombre parecido) [A] | https://mega.io |

### Mapas en Android [E]
La app My Maps se retiró en oct-2021. Se crea o importa en `mymaps.google.com` desde el navegador y se ve en Google Maps, pestaña de guardados, Mapas. Límites según blogs: KML/KMZ 5 MB, 10 capas, 2,000 elementos por capa; la ayuda oficial abierta [A] advierte que se pierden carpetas y geometrías múltiples. El repo ya tiene `mapas/google_my_maps`. Alternativa: abrir el KML en Google Earth para Android, que tiene imágenes históricas en escritorio y web [C].

### Descartado
- Modos `stealth`/`enhanced` de Firecrawl y cualquier "scraper anti-bloqueo" para medios que rechazan automatización.
- Resolver captchas (ComprasMX, PNT, CJF).
- Recuperar texto testado.
- Raspadores de terceros de Apify para CompraNet o DOF [E]: de pago, sin garantía, y lo oficial ya está disponible.
- Extracción automatizada de SIGER: un extracto indica que sus términos la prohíben.
- Servidores MCP mexicanos hallados (dof-mcp, Cifra, Datos MX) [E]: sin probar; no añaden gran cosa a lo que ya hay.

## C) Sin solución automática

| Qué | Ruta manual |
|---|---|
| SIGER (socios, poderes, folio mercantil) | Cuenta de usuario público en `rpc.economia.gob.mx`, búsqueda por nombre; derechos según el estado [E] |
| RPP de Guanajuato y de Querétaro (escrituras, servidumbres) | Folio real o ubicación; ventanilla o consulta con pago. No confirmé tarifas ni consulta remota |
| RAN: asientos, inscripciones, copias de actas | Ventanilla del RAN, con pago |
| Expedientes federales completos y tribunales agrarios | Juzgado o tribunal; el expediente electrónico es para las partes o exige firma [E] |
| Facturas (CFDI) de contratos | No son públicas en bloque [C]. Cuentas públicas e informes de la ASEG (PDF en `congreso-gto.s3.amazonaws.com` [E]) y de la ASF |
| Declaraciones de Querétaro | No hallé buscador estatal público de DECLARAQ; municipios publican versiones en sus portales [E] |
| Prensa que responde 403 | Abrir en el navegador y guardar PDF; Hemeroteca Nacional Digital (UNAM), parte solo en sala [E]; biblioteca con PressReader [C] |
| PNT | Consulta en navegador. Por regla del usuario no se proponen solicitudes de información |
| Imágenes aéreas históricas finas | Google Earth (deslizador de fechas) [C]; INEGI, ortofotos y fotografía aérea [E]; alta resolución reciente es de pago |
| Testados del contrato CFE | No hay herramienta; otras fuentes públicas |

## D) Dominios exactos

Prioritarios:
```
web.archive.org
psm.economia.gob.mx
www.plataformadigitalnacional.org
plataformadigital.guanajuato.gob.mx
upcp-compranet.buengobierno.gob.mx
repodatos.atdt.gob.mx
www.datos.gob.mx
sidof.segob.gob.mx
```
Según se use:
```
sise.cjf.gob.mx
datos.ran.gob.mx
phina.ran.gob.mx
rpc.economia.gob.mx
sistemaestatalanticorrupcion.guanajuato.gob.mx
congreso-gto.s3.amazonaws.com
offshoreleaks.icij.org
data.occrp.org
api.opensanctions.org
data.opensanctions.org
api.gleif.org
api.quienesquien.wiki
efts.sec.gov
data.sec.gov
dataspace.copernicus.eu
hndm.unam.mx
www.kvk.nl
```
No comprobé cuáles ya están permitidos (salvo que `comprasmx.buengobierno.gob.mx` responde). Algunos sitios pueden necesitar hosts secundarios. PyPI y apt normalmente vienen permitidos.

## E) Las cinco que más moverían la investigación

1. **Permitir `web.archive.org`**: recupera gacetas, actas y PDF retirados o caídos, incluido el contrato TUVR pendiente si fue capturado.
2. **PSM y SIGER**: es la vía oficial hacia socios y apoderados de la red corporativa mexicana.
3. **PDN y plataforma de Guanajuato**: cruzan servidores públicos con intereses declarados, en la zona prioritaria.
4. **Paquete forense y de grafos (B5 y B6)**: gratis, fecha y autentica PDF y ordena personas, empresas y actos.
5. **Contratos en bloque (B7)**: permite cruzar proveedores y servidumbres sin consultar uno por uno; rinde poco para los contratos propios de la CFE.

## Límites de esta revisión
- No había herramientas ListConnectors, SuggestConnectors ni SearchMcpRegistry. `ListPlugins` devolvió vacío; en plugins disponibles solo hubo paquetes legales genéricos (orientados a EE. UU. u operación interna), ninguno de registros mexicanos.
- Los conectores de plugins `bigdata.com`, `cloudflare`, `tubealfred`, `kling-ai` y varios de `data` no conectan (proxy); ninguno resuelve estos frenos salvo, quizá, bigdata.com para finanzas.
- No obtuve precios en créditos por proveedor ni vi avisos de términos por aceptar (aparecen al ejecutar).
