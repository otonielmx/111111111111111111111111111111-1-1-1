# Cadena de custodia de documentos

Cada archivo se descargó del sitio oficial, sin modificarlo. La huella SHA-256 permite a cualquiera comprobar que la copia es idéntica a la descargada.

| Archivo | Descarga (UTC) | Bytes | Págs. | SHA-256 | Última modificación en el servidor | Autor en metadatos | Programa de origen | Firma digital | Págs. sin texto |
|---|---|---|---|---|---|---|---|---|---|
| ASF_2016_0492_a.pdf | 2026-12-22T23:53:55+00:00 | 582107 | 22 | `31fbd2507ed5ece9437f3365e14425c3afcebed2ea24d327a61fbf4230899dcf` | Wed, 07 Feb 2018 20:06:08 GMT | Guadalupe Jorge Segura Reyes | Microsoft® Word 2013 | no | ninguna |
| ASF_2018_0502_a.pdf | 2026-12-22T23:53:57+00:00 | 2661392 | 108 | `3128a668526435bf44de2e7cd229498fe12a062b1d802987cb30a72a8049d5db` | Tue, 29 Oct 2019 22:48:20 GMT | Juan Carlos Romero Rivas | Microsoft® Word 2016 | no | [61, 91] |
| ASF_2018_0510_a.pdf | 2026-12-22T23:54:02+00:00 | 732938 | 51 | `f622a2d32b72f9c7f4587b80e2180bb8df1b4b35644a78e9a0e8dad444a615b5` | Wed, 19 Feb 2020 15:42:12 GMT | Fabiola Puon Correa | Microsoft® Word para Office 365 | no | ninguna |
| ASF_2019_0441_a.pdf | 2026-12-22T23:54:22+00:00 | 519780 | 30 | `c8360037fe96bc9ef93d6401979dbaf47036a0fc3ae423eba68ee15ccb327f65` | Sat, 20 Feb 2021 08:37:00 GMT | Maria Ines Hernandez Alvarado | Microsoft® Word para Office 365 | no | ninguna |
| ASF_2020_0476_a.pdf | 2026-12-22T23:54:24+00:00 | 313369 | 36 | `a6c8dbcd6c65ebe4ce08ec109d1fc89feaf9a14d4b9fd4d3bf70557c169ea33a` | Thu, 17 Feb 2022 21:52:42 GMT | Arturo Adrian Acuña Anaya | Nitro Pro 12 (12.10.1.487) | no | ninguna |
| CFEnergia_conflictos_Tuxpan_Tula.pdf | 2026-12-22T23:56:00+00:00 | 3430364 | 103 | `f52d10e4cc33a7a50aefdddcfc61317adf963b3355f4fe8c551f22c6e83a1435` | Fri, 28 Apr 2023 20:24:59 GMT | María Fernanda Narvaez Chávez | Microsoft® Word para Microsoft 365 | no | [92, 93, 94, 95] |
| CFEnergia_conflictos_Tula_Villa_de_Reyes.pdf | 2026-12-22T23:56:02+00:00 | 3944736 | 140 | `2602ed9074c034c3f5578178be4398de0649281c8b60de941be922a62ddfd8ba` | Fri, 28 Apr 2023 20:25:00 GMT | María Fernanda Narvaez Chávez | Microsoft® Word para Microsoft 365 | no | ninguna |
| SENER_resolutivo_impacto_social_TVDR.pdf | 2026-12-22T23:56:04+00:00 | 5275284 | 18 | `1be4d0769683134d5113ea9de7dfea0a7310ca8c33dde467e8ae766c9be1a237` | Thu, 19 Apr 2018 01:24:40 GMT | — | bizhub 4750 | no | todas |

**URL de origen**
- ASF_2016_0492_a.pdf: https://www.asf.gob.mx/Trans/Informes/IR2016ii/Documentos/Auditorias/2016_0492_a.pdf
- ASF_2018_0502_a.pdf: https://www.asf.gob.mx/Trans/Informes/IR2018b/Documentos/Auditorias/2018_0502_a.pdf
- ASF_2018_0510_a.pdf: https://www.asf.gob.mx/trans/informes/ir2018c/Documentos/Auditorias/2018_0510_a.pdf
- ASF_2019_0441_a.pdf: https://www.asf.gob.mx/Trans/Informes/IR2019c/Documentos/Auditorias/2019_0441_a.pdf
- ASF_2020_0476_a.pdf: https://www.asf.gob.mx/Trans/Informes/IR2020c/Documentos/Auditorias/2020_0476_a.pdf
- CFEnergia_conflictos_Tuxpan_Tula.pdf: https://www.cfenergia.com/wp-content/uploads/2023/04/Conflictos-economicos-ambientales-sociales-y-culturales-en-torno-al-Gasoducto-Tuxpan-Tula-.pdf
- CFEnergia_conflictos_Tula_Villa_de_Reyes.pdf: https://www.cfenergia.com/wp-content/uploads/2023/04/Conflictos-econo%CC%81micos-ambientales-sociales-y-culturales-entorno-al-Gasoducto-Tula-Villa-de-Reyes-.pdf
- SENER_resolutivo_impacto_social_TVDR.pdf: https://transparencia.energia.gob.mx/transparencia_focalizada/archivos/EV_IMP_SOCIAL/Proyecto_Tula_Villa_de_Reyes_Resolutivo_Testado_opt.pdf

**OCR**
- Solo un documento lo necesitó: el resolutivo de la SENER, escaneado en una multifuncional (metadato: "bizhub 4750", creado el 21-feb-2017, un día después de la fecha del oficio; modificado el 18-abr-2018, cuando se publicó la versión testada).
- La transcripción está en `evidencia/sener/SENER_resolutivo_OCR.md` (SHA-256 `bef3978ec127828e3fc9aaa39a36c74d3901ead30feefe4f095289392b81cc95`). Se hizo con el servicio Firecrawl sobre la misma URL, no sobre la copia local. Es una ayuda de lectura: **la prueba es el PDF**, y toda cita debe cotejarse contra la imagen de la página.
- El OCR conserva errores del original y propios (por ejemplo "attribuciones", "Págine").
- Los demás PDF traen texto nativo. Las páginas sin texto de ASF 502-DE (61, 91) y de CFEnergía Tuxpan–Tula (92-95) son gráficas o mapas.

**Límites**
- Ningún archivo trae firma electrónica. La autenticidad descansa en el dominio oficial de origen y en que la fecha de modificación del servidor coincide con la fecha interna de cada PDF.
- La descarga pasó por el proxy del entorno: no quedó registrada la IP real del servidor ni el certificado TLS.
- Esta bitácora no sustituye una copia certificada ni una fe de hechos notarial. Para juicio, lo sólido es pedir copia certificada a la dependencia o que un fedatario certifique la descarga; la huella demuestra que es el mismo archivo.
- No descargado: resolutivo ambiental 13HI2016G0024 de SEMARNAT (el servidor no respondió por http y dio 404 por https).
- Verificación: `sha256sum evidencia/*/*.pdf`

## El Marqués: acuerdo de donación de 15.5 millones (23-dic-2026)
- Origen: https://lasombradearteaga.segobqueretaro.gob.mx/getfile.php?p1=20220425-01.pdf (descarga directa, 86,979,248 bytes, 488 páginas; sha256 cd257a2f98f328688e3d0bb6b5f4dd4cb017d1b46dc70dd3f8fb20740687c7a6). El ejemplar completo no se guarda en el repositorio por su tamaño.
- `evidencia/elmarques/LaSombraDeArteaga_2022-04-15_num25_pp8964-8975_acuerdo_TGNH.pdf`: páginas 326-337 del PDF, extraídas con pdfseparate/pdfunite; sha256 b4ab16ee77ca8b88a8c62308a5af24fbbf01f29862467d338745b7ddc14457a4.
- `evidencia/elmarques/LaSombraDeArteaga_2022-04-15_num25_pp8964-8975_texto.txt`: texto de esas páginas con pdftotext; sha256 873e697a266bb8fbcbabe12d6e18342ecfa9ed6f763e609515f9c91b730b224f. Las páginas 8965-8973 son imágenes (escrito de la empresa y convenio marco) y no tienen capa de texto; se leyeron en imagen.
