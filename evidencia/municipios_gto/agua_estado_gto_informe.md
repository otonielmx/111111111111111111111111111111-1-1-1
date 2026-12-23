# Autoridades estatales de Guanajuato y el gasoducto Tula–Villa de Reyes (TGNH / TC Energy)
Corte: 23-dic-2026. Medios: curl, API pública de boletines, Playwright, WebSearch. Sin Firecrawl, sin copias de web.archive.org.

## Resultado central
No localicé ningún boletín, informe, denuncia, inspección, sanción o recomendación estatal que mencione contaminación o daño a agua, suelo o canales atribuido a este ducto. El alcance fue muy limitado: CEA/SAMA y PAOT no abrieron. "No localizado" no significa que no exista.

## 1. Lo hallado en boletines.guanajuato.gob.mx [OFICIAL] (ninguno trata de daños)
- 04-jun-2017, INAEBA. TransCanada "invertirá 1 millón 800 mil pesos para la construcción del Centro Comunitario Digital" en Salamanca; nombra el "Sistema Tula – Villa de Reyes".
  https://boletines.guanajuato.gob.mx/2017/06/04/proyecta-inaeba-nuevo-espacio-atencion-salmantinos-rezago-educativo/
- 28-nov-2017, INAEBA/INEA. TransCanada entregó un Centro Comunitario Digital Móvil.
  https://boletines.guanajuato.gob.mx/2017/11/28/320-mil-guanajuatenses-cambiado-vida-la-educacion/
- 09-sep-2018, INAEBA. Unidad móvil, por convenio INEA–Transcanada ligado a sus "intervenciones de obra en el estado".
  https://boletines.guanajuato.gob.mx/2018/09/09/suma-inaeba-equipo-tecnologico-para-atender-el-rezago-educativo-en-el-estado/
- 04-oct-2018, INAEBA. Salamanca donó terreno para el centro; "pasará por Salamanca la construcción de un ramal del Sistema Tula – Villa de Reyes".
  https://boletines.guanajuato.gob.mx/2018/10/04/recibe-inaeba-terreno-en-donacion-para-nuevo-ccd-en-comunidad-salmantina/
- 05-nov-2021, Protección Civil. TC Energía donó a la SSPE un camión de ataque rápido ("3 millones 050 mil pesos") para "promover la seguridad del gasoducto Tula-Villa de Reyes"; curso con los nueve municipios.
  https://boletines.guanajuato.gob.mx/2021/11/05/clausura-la-coordinacion-estatal-de-proteccion-civil-el-curso-de-capacitacion-para-el-manejo-de-emergencias-en-gasoductos/
- 05-nov-2025, SSyP (fuera del periodo). Taller de emergencias; menciona "180 kilómetros de gasoductos que cruzan nueve municipios" (no precisa que todos sean de este sistema). Representante de TC Energía: "cuando hemos tenido incidentes" (frase general, sin lugar, fecha ni ducto).
  https://boletines.guanajuato.gob.mx/2025/11/05/capacitan-expertos-de-mexico-y-estados-unidos-a-rescatistas-guanajuatenses-para-atender-emergencias-en-gasoductos/

Otro ducto, excluido: boletín 22-nov-2017 sobre Ramones II Sur (Engie).

## 2. Cruces con canales (documento federal, no estatal)
Oficio ASEA/UGI/DGGTA/1302/2016 (copia local: scratchpad/mun5/ASEA_1302-2016_modificacion.md, texto extraído; cotejar contra PDF). Entradas únicas (por ID) de canal/dren/acueducto con dependencia "CONAGUA/Distrito de Riego":
Salamanca 27 (54 filas; la tabla aparece repetida), Celaya 24, Juventino Rosas 19, San Luis de la Paz 12, Apaseo el Grande 9, San José Iturbide 8, Villagrán 6, Apaseo el Alto 4, San Diego de la Unión 2. Total aproximado: 111.
Son cruces proyectados, no daños. En las filas revisadas no se indica el número de distrito (011 o 085) ni el módulo.

## 3. Módulos y distritos de riego 011 / 085
No localicé convenios, permisos, quejas ni actas de módulos sobre cruces de este ducto. Buscado: WebSearch y boletines ("canal de riego", "distrito de riego", "módulo de riego", "Alto Río Lerma", "La Begoña").

## 4. Qué busqué en boletines (2016–2025)
gasoducto, gaseoducto, gas natural, TransCanada, TC Energy, Gas Natural de la Huasteca, TGNH, ducto, Villa de Reyes, lodos perforación, canal de riego, distrito de riego, módulo de riego, Alto Río Lerma, La Begoña, derrame, acuífero Valle de Celaya, Laguna Seca, calidad del agua pozos, monitoreo de acuíferos, Procuraduría Ambiental denuncia suelo, perforación direccional.
Límite: "ducto" devolvió 5,530 y solo se revisaron los 500 más recientes. No hice búsquedas específicas por "Irapuato-Valle" ni "Cuenca Alta del Río Laja".

## 5. Prensa / ONG (ya está en contaminacion_agua_suelo_informe.md)
[PRENSA] 27-may-2018, Zona Franca reproducida en Grieta: campesinos de San Luis de la Paz señalaron milpas derribadas. No reporta daño a agua ni actuación de autoridad estatal.
https://www.grieta.org.mx/index.php/2018/05/27/paso-de-gasoducto-por-san-luis-de-la-paz-causa-estragos-ambientales-y-dana-economia-de-comunidades-guanajuato/

## 6. Pendientes: no abrió
| URL | Resultado |
|---|---|
| https://agua.guanajuato.gob.mx/ | conexión cortada (curl); 502 (Playwright) |
| https://www.ceag.gob.mx/ | 502, el proxy no pudo conectar |
| https://paot.guanajuato.gob.mx/ | 403 del sitio, "Acceso Bloqueado" (políticas de seguridad); no se rodeó |
| https://app.guanajuato.gob.mx/ | respuesta vacía (curl); 403 (Playwright) |
| https://smaot.guanajuato.gob.mx/ | bloqueado por la red (CONNECT 403) |
| https://ecologia.guanajuato.gob.mx/ | bloqueado por la red |
| https://periodico.guanajuato.gob.mx/ | bloqueado por la red |
| https://www.congresogto.gob.mx/ (informes anuales PAOT) | bloqueado por la red |
| https://transparencia.guanajuato.gob.mx/ | bloqueado por la red |
| https://sinia.guanajuato.gob.mx/ | bloqueado por la red |
| https://servicios-ssp.guanajuato.gob.mx/atlas/hm/documentos/inspecciones_infra/infra2018/Estatal/Estatal_ptos_vulnerables.pdf | bloqueado por la red |

## 7. Solicitudes de transparencia sugeridas (PNT)
- PAOT: denuncias, inspecciones, resoluciones y recomendaciones 2017–2024 sobre TGNH/TransCanada o el gasoducto en los nueve municipios.
- SAMA/CEA: monitoreo de pozos cercanos a la traza y comunicaciones con TGNH.
- SSPE/Protección Civil: convenio y acta de la donación de 2021; incidentes registrados en el ducto.
- CONAGUA (federal): permisos de cruce en los distritos 011 y 085 y quejas de módulos.
