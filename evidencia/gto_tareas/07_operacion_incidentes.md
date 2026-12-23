# 07. Operación, pruebas, incidentes y protección civil del gasoducto en Guanajuato

Consulta: 23-dic-2026. Complementa el expediente (no repite capacitación y camión de nov-2021, convenio de El Divisador, fuga de La Tinaja, cruces de riego ni advertencias de la MIA sobre agua de prueba).

## Hallazgo principal: el atlas estatal sí incluye el ducto

El visor "Atlas de Riesgos del Estado de Guanajuato" del Atlas Nacional de Riesgos tiene el grupo "Coordinación Estatal de Protección Civil 2021 > Fenómeno Químico Tecnológico > Transporte por ductos > Gas Natural". [OFICIAL, leído en el servicio de mapas]

- Líneas ([capa 104](http://servicios2.cenapred.unam.mx:6080/arcgis/rest/services/AtlasEstatales/MapaGuanajuato/MapServer/104/query?where=1%3D1&outFields=*&returnGeometry=true&outSR=4326&f=json)): 20 registros, de varios operadores. Tres son "Ducto Tula - Villa de Reyes. Transportadora de Gas Natural de la Huasteca": uno "Tramo Apaseo el Alto - Salamanca" (81 km, 36 pulgadas) y dos "Tramo San José Iturbide - San Diego de la Unión" (91 km, 36 pulgadas). Los tres con intensidad "Muy alto"; fuente que cita el atlas: CFE.
- Puntos de "Exposición a transporte por ductos" ([capa 103](http://servicios2.cenapred.unam.mx:6080/arcgis/rest/services/AtlasEstatales/MapaGuanajuato/MapServer/103/query?where=1%3D1&outFields=DETALLES,NOMBRE,NOM_MUN,ADMINISTRA&returnGeometry=false&f=json)): 865 en total; [CÁLCULO] 128 de TGNH = 87 (ramal) + 41 (norte).

| Tramo | Puntos por municipio [CÁLCULO: conteo de registros] |
|---|---|
| Ramal (87) | Celaya 31, Apaseo el Grande 17, Villagrán 12, Juventino Rosas 12, Salamanca 9, Apaseo el Alto 6 |
| Norte (41) | San José Iturbide 25, San Luis de la Paz 16 |

- Los atributos de esos puntos son de vialidades (nombre del camino y quién lo administra): municipal 57+27, federal 11+3, estatal 7+3, particular 1; el resto N/D o N/A. Ejemplos: Querétaro–Irapuato, Palmillas–Apaseo el Grande, Celaya–Dolores Hidalgo, Querétaro–San Luis Potosí. Interpretarlos como cruces del ducto con caminos es inferencia mía [SIN VERIFICAR].
- **Discrepancia:** el atlas pone 36 pulgadas al ramal; el resolutivo ambiental de la ASEA dice 24 pulgadas (evidencia/municipios_gto/ambos_ASEA_1054-2016_resolutivo_MIA.md).
- El atlas no dice en lo leído cuándo se cargaron los trazos; "2021" es el nombre del grupo (hay capas de inundación rotuladas 2026).
- La capa de puntos no registra ninguno en San Diego de la Unión, aunque la línea lo menciona.

## Cronología

| Fecha | Hecho | Quién | Monto | Fuente | Etiqueta |
|---|---|---|---|---|---|
| 30-sep-2016 (resolutivo; fecha según expediente) | Condiciona a: plan de emergencias, procedimiento de fugas, brigadas, capacitación, "un programa de simulacros en el que se contemplen fugas, incendio y explosion" y manual de operación y mantenimiento. Prevé 11 válvulas de seccionamiento en la línea de 36" y 4 en el ramal de 24". No se localizaron informes de cumplimiento. | ASEA | — | evidencia/municipios_gto/ambos_ASEA_1054-2016_resolutivo_MIA.md (lista en p. 76 de 91 o junto a ella) | [OFICIAL, leído en copia del repositorio] |
| 20-feb-2017 | Oficio 117.-DGISOS.100/2017: pide garantizar en la operación el cumplimiento de la norma de señalamientos, para evitar eventos no planificados y que en contingencia se conozcan los procedimientos; y libre y seguro tránsito en vías aledañas al área núcleo. | SENER, Dirección General de Impacto Social y Ocupación Superficial | — | [resolutivo](https://transparencia.energia.gob.mx/transparencia_focalizada/archivos/EV_IMP_SOCIAL/Proyecto_Tula_Villa_de_Reyes_Resolutivo_Testado_opt.pdf) (18 pp.; página exacta no determinada) | [OFICIAL, leído] |
| 2T-2022 | Terminación mecánica del ramal ("lateral section"). | TC Energy | — | [reporte 3T-2022](https://www.tcenergy.com/announcements/2022/2022-11-09-tc-energy-reports-strong-third-quarter-2022-results/) | [EMPRESA, leído] |
| 3T-2022 (publicado 9-nov-2022) | Operación comercial del tramo norte ("VdR North"). En esa fecha esperaba el ramal y el tramo sur en 2023. No da día. | TC Energy | — | mismo enlace | [EMPRESA, leído] |
| 3T-2023 (publicado 8-nov-2023) | Operación comercial del ramal, "serving power generation in the state of Guanajuato". No nombra la central ni da día. | TC Energy; comentario de resultados | — | [reporte trimestral 3T-2023](https://www.tcenergy.com/siteassets/pdfs/investors/reports-and-filings/annual-and-quarterly-reports/2023/tce-2023-q3-quarterly-report.pdf), pp. 4 y 44 del PDF | [EMPRESA, leído] |
| 16-feb-2024 | Confirma el ramal en 3T-2023 y atribuye a él mayores ingresos esperados en 2024. | TC Energy | — | [reporte 4T-2023](https://www.tcenergy.com/siteassets/pdfs/investors/reports-and-filings/annual-and-quarterly-reports/2023/tce-2023-q4-quarterly-report.pdf) | [EMPRESA, leído] |
| 11-nov-2026 | Fuga de gas en La Tinaja, Salamanca. **No es de este ducto según las fuentes:** unas la atribuyen a un ducto de Pemex de gas LP (El Sol de Salamanca); el expediente registra que la mayoría la atribuye a Cenagas. Se mencionó toma clandestina. | Prensa | — | [El Sol de Salamanca, publicación en Facebook](https://www.facebook.com/elsoldesalamanca.OEM/posts/%EF%B8%8F-una-fuga-de-gas-lp-en-un-ducto-de-pemex-moviliz%C3%B3-a-cuerpos-de-emergencia-en-la/1813541437478567/) | [PRENSA, solo extracto de buscador] |

## Otras constancias

- **Atlas municipales:** el buscador muestra atlas 2023 de [Salamanca](http://rmgir.proyectomesoamerica.org/AtlasMunPDF/2023/11027_SALAMANCA_2023.pdf), [Celaya](http://rmgir.proyectomesoamerica.org/AtlasMunPDF/2023/11007_CELAYA_2023.pdf) y [San Luis de la Paz](http://rmgir.proyectomesoamerica.org/AtlasMunPDF/2023/11033_SAN_LUIS_DE_LA_PAZ_2023.pdf). El extracto del de Salamanca menciona un "Punto de medición y regulación en el transporte de gas natural por ducto", sin operador visible: no atribuir. **No los abrí**: el host está bloqueado. [SIN VERIFICAR, extracto de buscador]
- **CFEnergía, "Conflictos... gasoducto Tula-Villa de Reyes"** (nov-2021; opinión de la autora, según su aviso): las menciones de explosiones que revisé son temores y antecedentes de robo de combustible en Hidalgo, no incidentes en Guanajuato. [enlace](https://www.cfenergia.com/wp-content/uploads/2023/04/Conflictos-econo%CC%81micos-ambientales-sociales-y-culturales-entorno-al-Gasoducto-Tula-Villa-de-Reyes-.pdf) [OFICIAL-filial, leído por búsqueda de términos]
- **Incidentes 2019-2026:** en las búsquedas hechas no apareció fuga, explosión, olor, daño por tercero ni toma clandestina atribuida a TGNH en Guanajuato. No prueba que no hayan ocurrido.

## No se pudo establecer

- Día exacto de inicio de operación de cada tramo; acta o aviso ante CRE, CENAGAS o ASEA.
- Fechas y resultados de pruebas hidrostáticas; venteos o quema de gas al arranque; dictamen preoperativo.
- Simulacros realizados con la empresa (estatales o municipales) y cumplimiento de la condición de la ASEA.
- Si los atlas municipales nombran el ducto de TGNH; atlas de los otros seis municipios.
- Quejas por señalización o derecho de vía ya en operación; mantenimiento de caminos (salvo lo ya registrado en el expediente).

## Hosts bloqueados (403 del proxy; no se abrieron)

rmgir.proyectomesoamerica.org, proteccioncivil.guanajuato.gob.mx, seguridad.guanajuato.gob.mx, www.zonafranca.mx, www.facebook.com; 104.209.210.233 (ya conocido).

Sin respuesta, sin ser 403 del proxy: www.asea.gob.mx (502). www.milenio.com devolvió 403 del propio sitio y no se abrió.

El atlas nacional y el servidor de CENAPRED cortaban la conexión con curl (no 403); se leyeron con Firecrawl.

## Consultas que requieren trabajo manual

1. Abrir desde otra red los atlas municipales 2023 de Salamanca, Celaya y San Luis de la Paz y buscar "Huasteca", "TC", "Tula-Villa de Reyes".
2. En el visor del atlas estatal, activar "Transporte por ductos > Gas Natural" y capturar la imagen del trazo para publicación.
3. Coordinación Estatal de Protección Civil y unidades municipales: programa interno o plan de emergencias del ducto y bitácora de simulacros y reportes 911 desde 2022.
4. ASEA y CRE/CNE: avisos de inicio de operaciones, informes de cumplimiento del resolutivo y registro de incidentes del permiso G/19897/TRA/2017.
5. Recorrido en campo de los postes de señalización en los cruces de la capa 103.
