# OCR completo de la cuenta pública de Celaya y búsqueda
Corte: 23-dic-2026.

## Resumen (diez líneas)
1. OCR terminado: 7,629 de 7,629 páginas pendientes (pág. 3 en adelante), 300 ppp, español, con detección de orientación; 0 fallidas.
2. Total con texto: 12,003 páginas [CÁLCULO 4,374 + 7,629]. Quedan 1,269 de 1,270 PDF procesados.
3. Pendiente: 1 PDF no procesable (2018/05/022-2017.pdf; pdfinfo no da páginas).
4. Las páginas 1-2 (y los 29 prioritarios) conservan el OCR anterior a 130 ppp; no se rehicieron.
5. Ningún hallazgo ligado al gasoducto Tula-Villa de Reyes.
6. Cero apariciones: TransCanada, TC Energ, Transportadora de Gas, Huasteca, TGNH, "Villa de Reyes" (ligado a Tula), permiso G/19897, contrato SE-DM-TUVR.
7. "Derecho de vía", "servidumbre", "ducto" y "gas natural" aparecen, pero en asuntos ajenos (tabla abajo).
8. Donativo/donación, notario, ejido, amparo, licencia y uso de suelo: muchas apariciones; ninguna de las revisadas se liga al ducto.
9. No hubo hallazgos importantes que verificar en imagen.
10. Cero coincidencias no prueba que no exista pago, permiso o donativo: el conjunto es sobre todo gasto, obra y transparencia, y el OCR puede fallar.

## Cobertura
| Medida | Cifra |
|---|---|
| Páginas pendientes al inicio / procesadas ahora | 7,629 / 7,629 |
| Fallidas / rehechas a 200 ppp | 0 / 0 |
| Páginas con menos de 40 caracteres (todas las 12,003) | 307 (blancas, fotos, planos o OCR ilegible; no se separaron) |
| PDF sin procesar | 1 (2018/05/022-2017.pdf, dañado) |

Texto: `gto35/e36/ocr/<hash>/pNNN.txt` (mismo esquema). Correspondencia hash, archivo y enlace: `gto35/e36/cp_rows.tsv`.
Guiones, avance y búsqueda: `gto35/45_ocr/` (`ocr45.py`, `avance.txt`, `buscar.py`). Se buscó también en los textos de `mun5/celaya3` (no se transcriben nombres de particulares).

## Apariciones por término (cuenta pública + mun5/celaya3)
| Término | Apariciones | Páginas o textos | Archivos |
|---|---|---|---|
| gasoducto | 1 | 1 | 1 (es un nombre de archivo en un listado de sumas SHA, no un documento) |
| ducto | 2 | 2 | 2 |
| gas natural | 3 | 1 | 1 |
| TransCanada, TC Energ, Transportadora de Gas, Huasteca, TGNH | 0 | 0 | 0 |
| donativo | 217 | 80 | 80 |
| donación | 1,503 | 169 | 169 |
| servidumbre | 4 | 4 | 4 |
| derecho de vía | 3 | 3 | 3 |
| licencia de construcción | 26 | 26 | 26 |
| uso de suelo | 6 | 6 | 6 |
| notario | 676 | 409 | 383 |
| ejido | 856 | 421 | 407 |
| amparo | 77 | 42 | 40 |

En `mun5/celaya3` las páginas no están separadas: cada texto cuenta como una.

## Coincidencias descartadas
Todo [OFICIAL] (leído en el texto OCR; no verificado en imagen). La carpeta (año/mes) es la de publicación en el sitio, no la fecha del documento. Enlace = página oficial de listado donde está el PDF; base https://cuentapublica.celaya.gob.mx/consultas/informacion-financiera/iaf/9iaf_faismfortamun/

| Archivo | Pág. | Cita breve | Motivo de descarte | Listado |
|---|---|---|---|---|
| 2016 SEDESHU-GTO-PISBCC-CFE-07-2016.pdf (carpeta 2017/06) | 6 | "las servidumbres de paso" | Convenio de electrificación (CFE), no gas | 2016recursosfaism/ |
| 2018/05/CFE-SEDESHU-07-17.pdf | 6 | "las servidumbres de paso" | Mismo tipo de convenio con CFE | 2017recursosfaism/ |
| 2018/05/PIDMC-CFE-07-2018-contrato.pdf y PISBCC-CFE-07-2018-contrato.pdf | 11 | "las servidumbres de paso" | Convenios con CFE, no gas | 2018recursosfaism/ |
| 2018/10/176-2017-acta.pdf | 1 | "CANALIZACION CON DUCTO DE 4\"" | Concepto de obra municipal | 2017-fondo-fortalecimiento-a-los-municipios/ |
| 2016 acta-40 (carpeta 2017/07) | 4 | "EL DUCTO NARANJA REFORZADO" | Instalación eléctrica de vivienda | 2016recursosfaism/ |
| 2021/02/062-2021, contrato y acta | 1 y 4 | "(DONACION DE PEMEX)" | Obra de carpeta asfáltica; donación de Pemex, sin relación con este ducto | 2021-fondo-fortalecimiento-a-los-municipios-2/ |

Transparencia municipal (`mun5/celaya3`; copias de hojas publicadas en Google Drive, índice en `mun5/celaya3/links.txt`):
- "gas natural": conversión de equipos de carburación de vehículos (registro fechado 15/04/2021). Gas vehicular.
- "derecho de vía": proyecto 24/IMIPE/2021 de ciclovía en derecho de vía concesionado, y un texto normativo sobre obras viales.
- Donativo y donación: registros de DIF, JUMAPA, Patronato de la Feria, inventarios de bienes y formatos vacíos. No aparece TGNH ni TC Energy como donante o donataria.

Notario, ejido, amparo, licencia de construcción y uso de suelo: se revisaron muestras y cruces por término, no una por una. Las muestras son escrituras de contratistas ante notario, cláusulas tipo de contratos de obra (licencia, perito responsable) y contratos CEAG de agua. Ninguna página junta estos términos con el gasoducto.

## No se pudo establecer
- Si Celaya recibió donativos, derechos o licencias de TGNH: no aparece en este conjunto.
- Contenido del PDF dañado y de las páginas casi sin texto.

## Hosts bloqueados
Ninguno: no se navegó.

## Consultas que requieren trabajo manual
- Abrir a mano 2018/05/022-2017.pdf.

## Datos personales
Los textos en `e36/ocr/` y `mun5/celaya3/` contienen nombres de particulares; no copiarlos al repositorio.
