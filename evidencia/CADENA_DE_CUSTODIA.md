# Cadena de custodia de documentos

Cada archivo se descargó del sitio oficial, sin modificarlo. La huella SHA-256 permite a cualquiera comprobar que la copia es idéntica a la descargada.

| Archivo | Descarga (UTC) | Bytes | Págs. | SHA-256 | Última modificación en el servidor | Autor en metadatos | Programa | Firma digital | Págs. sin texto |
|---|---|---|---|---|---|---|---|---|---|
| ASF_2016_0492_a.pdf | 2026-12-22T23:53:55+00:00 | 582107 | 22 | `31fbd2507ed5ece9437f3365e14425c3afcebed2ea24d327a61fbf4230899dcf` | Wed, 07 Feb 2018 20:06:08 GMT | Guadalupe Jorge Segura Reyes | Microsoft® Word 2013 | no | ninguna |
| ASF_2018_0502_a.pdf | 2026-12-22T23:53:57+00:00 | 2661392 | 108 | `3128a668526435bf44de2e7cd229498fe12a062b1d802987cb30a72a8049d5db` | Tue, 29 Oct 2019 22:48:20 GMT | Juan Carlos Romero Rivas | Microsoft® Word 2016 | no | [61, 91] |
| ASF_2018_0510_a.pdf | 2026-12-22T23:54:02+00:00 | 732938 | 51 | `f622a2d32b72f9c7f4587b80e2180bb8df1b4b35644a78e9a0e8dad444a615b5` | Wed, 19 Feb 2020 15:42:12 GMT | Fabiola Puon Correa | Microsoft® Word para Office 365 | no | ninguna |
| ASF_2019_0441_a.pdf | 2026-12-22T23:54:22+00:00 | 519780 | 30 | `c8360037fe96bc9ef93d6401979dbaf47036a0fc3ae423eba68ee15ccb327f65` | Sat, 20 Feb 2021 08:37:00 GMT | Maria Ines Hernandez Alvarado | Microsoft® Word para Office 365 | no | ninguna |
| ASF_2020_0476_a.pdf | 2026-12-22T23:54:24+00:00 | 313369 | 36 | `a6c8dbcd6c65ebe4ce08ec109d1fc89feaf9a14d4b9fd4d3bf70557c169ea33a` | Thu, 17 Feb 2022 21:52:42 GMT | Arturo Adrian Acuña Anaya | Nitro Pro 12 (12.10.1.487) | no | ninguna |

**URL de origen**
- ASF_2016_0492_a.pdf: https://www.asf.gob.mx/Trans/Informes/IR2016ii/Documentos/Auditorias/2016_0492_a.pdf
- ASF_2018_0502_a.pdf: https://www.asf.gob.mx/Trans/Informes/IR2018b/Documentos/Auditorias/2018_0502_a.pdf
- ASF_2018_0510_a.pdf: https://www.asf.gob.mx/trans/informes/ir2018c/Documentos/Auditorias/2018_0510_a.pdf
- ASF_2019_0441_a.pdf: https://www.asf.gob.mx/Trans/Informes/IR2019c/Documentos/Auditorias/2019_0441_a.pdf
- ASF_2020_0476_a.pdf: https://www.asf.gob.mx/Trans/Informes/IR2020c/Documentos/Auditorias/2020_0476_a.pdf

**Límites**
- Ningún archivo trae firma electrónica: la autenticidad descansa en que proviene del dominio oficial de la ASF y en la fecha de modificación que reporta el servidor, que coincide con la fecha de creación interna de cada PDF.
- La descarga pasó por el proxy del entorno, así que no quedó registrada la dirección IP real del servidor.
- Esta bitácora no sustituye una copia certificada ni una fe de hechos notarial. Para presentarlo en juicio, lo sólido es pedir copia certificada a la ASF o que un fedatario certifique la descarga; la huella sirve para demostrar que es el mismo archivo.
- No hizo falta OCR: los cinco PDF traen texto nativo. Las dos páginas sin texto de la auditoría 502-DE (61 y 91) son gráficas.
- Verificación: `sha256sum evidencia/asf/*.pdf`
