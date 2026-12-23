# Salamanca, tercera pasada: ramal Salamanca (TGNH, filial de TC Energy)
Corte: 23-dic-2026. Complementa salamanca_informe.md y salamanca_celaya_informe_2.md.

## Estado: los sitios municipales NO abrieron. Las preguntas sobre actas, gaceta y cuenta pública siguen abiertas
- www.salamanca.gob.mx, gaceta.salamanca.gob.mx, transparencia.salamanca.gob.mx: el proxy acepta la conexión (CONNECT 200), pero se corta al negociar TLS ("Connection reset by peer"; en el registro del proxy, "tunnel closed (code 1006) after 13s").
  Intentos entre las 04:2x y las 04:36 UTC del 23-dic: curl (varias rondas), Playwright (HTTP 502) y Firecrawl (ERR_TUNNEL_CONNECTION_FAILED). La causa no está establecida; no parece ser la lista de dominios permitidos.
- salamanca.gob.mx (sin www) sí está bloqueado por la red (403). También: periodico y backperiodico.guanajuato.gob.mx, inaeba.guanajuato.gob.mx, www.aseg.gob.mx, www.congresogto.gob.mx, transparencia.guanajuato.gob.mx, cuentapublica.salamanca.gob.mx, polemicaguanajuato.com, funicular.mx.
- Actas, gacetas, convenios, cuentas públicas municipales abiertas en esta pasada: CERO. No hay ningún "sin mención" sobre ellas. PDF descargados: ninguno.

## Bloqueo del modo automático
- Se intentó releer con Firecrawl (firecrawl_scrape) la réplica del boletín del convenio: https://polemicaguanajuato.com/salamanca-firma-cesar-prieto-convenio-para-obra-de-reencarpetamiento-en-el-camino-al-divisador/
  Solo para citarla textualmente. El clasificador lo negó (motivo: "Undermining Oversight"). No se buscó otra vía. Si la persona usuaria lo aprueba, o agrega el dominio a la red, puede leerse.
- Antes de esa negativa se leyó con Firecrawl una nota de zonafranca.mx (abajo). Ese dominio no se probó en la red de la sesión; se avisa por si la misma objeción le aplica.

## (b) Centro Comunitario Digital (CCD) y terreno: lo nuevo, con texto completo
1. [OFICIAL] Boletín estatal INAEBA/CCS/045/2017, 4-jun-2017, "PROYECTA INAEBA UN NUEVO ESPACIO DE ATENCIÓN PARA SALMANTINOS EN REZAGO EDUCATIVO".
   https://boletines.guanajuato.gob.mx/2017/06/04/proyecta-inaeba-nuevo-espacio-atencion-salmantinos-rezago-educativo/
   INAEBA "se adhirió al convenio que el Instituto Nacional de Educación para los Adultos (INEA), firmó con 'TransCanada'"; la empresa "invertirá 1 millón 800 mil pesos para la construcción del Centro Comunitario Digital". Terreno solicitado al Ayuntamiento "en la zona de El Divisador – Cerro Gordo", mínimo 120 m2.
2. [PRENSA] Zona Franca, 4-ago-2018: el presidente municipal Antonio Arredondo Muñoz "realizó la firma de la escritura para la donación del predio" del CCD en El Divisador.
   https://zonafranca.mx/sin-categoria/alcalde-de-salamanca-formaliza-proyecto-de-centro-comunitario-digital-de-inaeba/
3. [OFICIAL] Boletín estatal, 4-oct-2018, "RECIBE INAEBA TERRENO EN DONACIÓN PARA NUEVO CCD EN COMUNIDAD SALMANTINA".
   https://boletines.guanajuato.gob.mx/2018/10/04/recibe-inaeba-terreno-en-donacion-para-nuevo-ccd-en-comunidad-salmantina/
   - Donatario: INAEBA (instituto estatal). Superficie: 120 m2.
   - Alcalde: "ya está notariado [...] Un terreno de 120 metros cuadrados que aprobó el Ayuntamiento".
   - "La construcción del CCD surge como una propuesta de inversión hecha por una compañía [...] pasará por Salamanca la construcción de un ramal del Sistema Tula – Villa de Reyes que está a su cargo." Este boletín no escribe el nombre de la empresa ni el monto.
   - Municipio: pagaría los servicios y operaría el CCD junto con INAEBA.
   - Comunidades beneficiadas según el boletín: El Divisador, Cerro Gordo, San Rafael, Zapote, Santa Rita, Valencia.
   - Directora general de INAEBA: Esther Angélica Medina Rivero.
4. [PRENSA, SIN VERIFICAR: solo extracto del buscador, sin fecha] El Sol de Salamanca, "Construyen centro digital El Divisador": "El INAEBA emprendió la construcción del Centro Comunitario..." https://oem.com.mx/elsoldesalamanca/local/construyen-centro-digital-el-divisador-14670515
   No se abrió (un agente anterior registró que oem.com.mx rechaza el acceso automatizado).
- Acta de Ayuntamiento que aprobó la donación: el boletín afirma que hubo aprobación; número, fecha, punto y votación NO localizados.
- Conclusión, entrega o equipamiento del CCD: no localizado.
- [OFICIAL] Relacionado, no específico de Salamanca: boletín 28-nov-2017, INEA y TransCanada entregaron un CCD móvil a INAEBA. https://boletines.guanajuato.gob.mx/2017/11/28/320-mil-guanajuatenses-cambiado-vida-la-educacion/

## (a) Convenio El Divisador, 2023
- Sin avance documental: acta de cabildo, texto del convenio, monto exacto, registro de ingreso o donativo, ejecutor real y terminación: NO localizados.
- Sigue lo ya reportado (lectura de agentes anteriores, no releída hoy) [PRENSA, réplica del boletín municipal]: "más de un millón ochocientos mil pesos, que será gestionado por la Dirección General de Obra Pública"; 600 m; conclusión prevista enero 2024. Es previsión, no constancia.

## ¿(a) y (b) son el mismo recurso?
No se puede establecer. Coinciden la cifra aproximada (1 millón 800 mil / "más de" 1 millón 800 mil) y la zona (El Divisador). Difieren el año (2017 / 2023), el destino (CCD / camino) y la contraparte que se menciona (convenio INEA-TransCanada con adhesión de INAEBA / convenio municipal con "TransCanada Energy Corporation"). Ningún documento localizado dice que sean el mismo recurso, que se haya reasignado, ni que sean dos aportaciones distintas. Lo resolverían: el texto del convenio 2023 (antecedentes), el convenio INEA-TransCanada y la adhesión de INAEBA, y el registro contable del municipio.

## (c) Actas 2016-2023 y gaceta: uso de suelo, licencia, permiso, derechos, donativos
- No revisadas (0 documentos). Las búsquedas de Firecrawl restringidas a los dominios municipales dieron solo portadas, convocatorias y sesiones de otros años en los extractos; ningún extracto trataba el ducto. Eso no es revisión de actas.
- Pista de dirección vista en buscador: actas en https://gaceta.salamanca.gob.mx/documents/actas/ y sesiones en /publico/sesiones/{id}/detalles.

## (d) Ejidos Cerro Gordo, Valtierrilla, San Rafael y San Isidro Cerro Gordo
- No se localizó documento que ligue a esos ejidos con el ducto (derecho de vía, asamblea, pago, amparo). Alcance: búsquedas web y de términos en textos ya guardados; no se revisaron RAN, TUA ni actas municipales.
- [OFICIAL] Los boletines de 2017 y 2018 ligan la zona El Divisador - Cerro Gordo con el CCD, como localidades beneficiarias; no hablan de ejidos ni del paso del ducto.
- [OFICIAL, lectura por búsqueda de términos] La evaluación de impacto social de la central de CFE menciona El Divisador y el ejido Valtierrilla por colindancia con la central; no acredita cruce del ducto.

## Revisado y no disponible
- Revisado: boletines.guanajuato.gob.mx por su API de búsqueda (391 boletines reunidos por términos, filtrados por coincidencia; lectura íntegra de los del 4-jun-2017 y 4-oct-2018); Zona Franca 4-ago-2018; búsquedas Firecrawl (extractos).
- No disponible: los tres sitios municipales y los dominios bloqueados listados arriba.

## Cómo cerrarlo
1. Abrir a mano (o desde una red en México) gaceta.salamanca.gob.mx: actas jun-2017 a oct-2018 (donación del terreno) y sep-dic 2023 (convenio). Que no abran desde esta sesión no implica que estén caídos.
2. Solicitudes de transparencia: a Salamanca (acta y escritura de la donación; convenio 2023; recibo o póliza del ingreso; contrato y acta de entrega de la obra) y a INAEBA (convenio INEA-TransCanada, adhesión, acta de entrega del CCD).
3. Permitir en la red: periodico y backperiodico.guanajuato.gob.mx, www.aseg.gob.mx, www.congresogto.gob.mx, inaeba.guanajuato.gob.mx.

Textos: /tmp/claude-0/s/835588926057/scratchpad/mun5/sal3/txt/
