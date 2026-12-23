# Verificación de citas [M] de TRATADOS_PERTINENTES.md

Fecha de consulta: 23-dic-2026. Este informe solo coteja textos. No afirma que nadie haya violado un tratado o una ley. No se editó el repositorio.

## Advertencias sobre las fuentes

- **Canadá (CFPOA, ESTMA):** laws-lois.justice.gc.ca respondió con una página de verificación de seguridad (403) y no se eludió. Se leyó el XML del repositorio de GitHub de la organización `justicecanada` ("The consolidated Acts and regulations of Canada"), que remite al sitio de Justice Laws. Los XML leídos traen `current-date` 2025-07-24: **no se pudo comprobar si hubo reformas posteriores**. Antes de publicar, cotejar en navegador.
- **OCDE:** www.oecd.org mostró página de verificación y legalinstruments.oecd.org no está permitido. La Convención se leyó en el decreto promulgatorio del DOF, que es texto oficial mexicano en español.
- **T-MEC:** se leyó el DOF del 29-jun-2020 (1,101 páginas). www.dof.gob.mx falló por certificado y se usó dof.gob.mx, con verificación TLS activa.

Enlaces:
- CFPOA: https://raw.githubusercontent.com/justicecanada/laws-lois-xml/main/eng/acts/C-45.2.xml (página oficial, no abierta: https://laws-lois.justice.gc.ca/eng/acts/C-45.2/)
- ESTMA: https://raw.githubusercontent.com/justicecanada/laws-lois-xml/main/eng/acts/E-22.7.xml (página oficial, no abierta: https://laws-lois.justice.gc.ca/eng/acts/E-22.7/)
- Convención OCDE: https://dof.gob.mx/nota_detalle.php?codigo=4954471&fecha=27/09/1999
- T-MEC: https://dof.gob.mx/2020/SRE/T_MEC_290620.pdf (las páginas citadas son la impresa del DOF, Segunda Sección)

## Cotejo

| # | Cita en el mapa | Texto literal breve | Resultado |
|---|---|---|---|
| 1 | CFPOA art. 3, cohecho a funcionario extranjero | "in order to obtain or retain an advantage in the course of business, directly or indirectly gives, offers or agrees to give or offer [...] advantage or benefit of any kind to a foreign public official or to any person for the benefit of a foreign public official" (3(1)) | **Confirmada** (texto a 2025-07-24). Precisar: exige que sea contraprestación por un acto u omisión, o para inducir a usar su posición (3(1)(a) y (b)). Pena: hasta 14 años (3(2)) |
| 2 | CFPOA, pagos de facilitación derogados desde 2017 | "(4) and (5) [Repealed, 2013, c. 26, s. 3]"; el art. 3 vigente tiene `inforce-start-date` 2017-10-31 | **Parcial:** consta que los párrafos (4) y (5) se derogaron (ley de 2013, c. 26) y que la versión vigente del art. 3 rige desde el 31-oct-2017. El XML no reproduce el texto derogado: que fuera la excepción de pagos de facilitación **no es verificable aquí** |
| 3 | CFPOA: "cualquiera puede informar" (a RCMP o fiscalía) | "An information may be laid [...] only by an officer of the Royal Canadian Mounted Police or any person designated as a peace officer" (art. 6) | **Corregir a:** "solo un agente de la RCMP (o persona designada) puede presentar la *information* (acto formal de acusación) (art. 6)". Que un particular pueda avisar a la RCMP: no verificable aquí; la ley no lo regula |
| 4 | CFPOA: "Delito grave sin prescripción general en Canadá" | "guilty of an indictable offence" (3(2)) | **Parcial:** confirmado que es *indictable offence*. La ausencia de prescripción **no es verificable aquí** (no está en esta ley) |
| 5 | CFPOA: "La empresa canadiense y personas"; "donativo a entidad pública no basta por sí" | Fuera de Canadá aplica a ciudadanos, residentes permanentes y a "a public body, corporation, society, company [...] organized under the laws of Canada or a province" (5(1)) | **Confirmada con precisión:** la extensión extraterritorial del 5(1) no menciona filiales constituidas en México. Eso no excluye otras vías de responsabilidad de la matriz. "Donativo no basta" es interpretación: la ley exige beneficio al funcionario o a otra persona "for the benefit of" él |
| 6 | (complemento) CFPOA y municipios | "foreign state [...] includes (a) any political subdivision of that country" (art. 2) | Dato útil: incluye gobiernos subnacionales. El art. 4 tipifica además las irregularidades contables para cometer u ocultar el cohecho |
| 7 | ESTMA: "se refiere a desarrollo comercial de petróleo, gas y minerales; aplicación a transporte por ducto dudosa" | "commercial development of oil, gas or minerals means (a) the exploration or extraction [...]; (b) the acquisition or holding of a permit [...] to carry out any of the activities referred to in paragraph (a); or (c) any other prescribed activities" (art. 2) | **Confirmada** en la definición: el transporte no está enumerado. Límite: no se revisó el reglamento, así que no consta si (c) tiene actividades prescritas. Ojo: "entity" incluye a quien **controla** a una sociedad dedicada a extracción (art. 2); no basta decir "es transportista" sin revisar el grupo |
| 8 | (complemento) ESTMA, pagos y umbral | "payee means (a) any government in Canada or in a foreign state"; umbral "$100,000" si no hay otro prescrito (9(2)(b)); pago "in relation to the commercial development of oil, gas or minerals" | Sirve para acotar: los gobiernos extranjeros son receptores reportables, pero solo por pagos ligados a esa actividad y en las categorías de la ley. Becas a particulares no encajan en "payee" |
| 9 | Convención OCDE art. 1 | "ofrezca, prometa o efectúe un pago indebido u otra ventaja [...] a un servidor público extranjero en su beneficio o en el de un tercero [...] con el propósito de obtener o mantener un negocio" | **Confirmada**. Art. 1.4.b: "país extranjero" incluye todos los niveles de gobierno, "de nacional a local" |
| 10 | Convención OCDE art. 2 | "establecer la responsabilidad de las personas morales por el cohecho a un servidor público extranjero" | **Confirmada** |
| 11 | Convención OCDE art. 8 | "prohibir el establecimiento de cuentas no registradas y [...] transacciones inadecuadamente identificadas, el registro de gastos no existentes" | **Confirmada** |
| 12 | Revisión entre pares: Grupo de Trabajo de la OCDE | Art. 12: programa de seguimiento "realizado dentro del Grupo de Trabajo de la OCDE sobre Cohecho en Transacciones Comerciales Internacionales" | **Confirmada** (art. 12). "No hay petición individual con fallo": el art. 12 solo prevé seguimiento entre Partes; es inferencia, no texto |
| 13 | Líneas Directrices OCDE: no vinculantes; "nadie de forma vinculante" | No se leyó el texto de las Directrices. El procedimiento del PNC de México (sept-2021) dice que busca favorecer "la adopción voluntaria de las Directrices" (numeral 4) | **No verificable aquí** en su texto. Apoyo indirecto oficial: https://www.gob.mx/cms/uploads/attachment/file/667007/Procedimiento_Instancias_Espec_ficas__PNC__septiembre_2021__v.3.pdf. La URL de la versión en español de 2011 en oecd.org respondió 410. No citar capítulos ni la edición 2023 sin cotejo |
| 14 | T-MEC 14.2.4 | "un inversionista solo podrá someter una reclamación a arbitraje conforme a este Capítulo según dispuesto en el Anexo 14-C [...], el Anexo 14-D [...México-Estados Unidos] o el Anexo 14-E" (p. 367) | **Confirmada**. La conclusión "sin arbitraje Canadá-México" vale para reclamos nuevos; el 14-C (heredados) sí incluía a las tres Partes |
| 15 | T-MEC Anexo 14-C | "El consentimiento de una Parte conforme al párrafo 1 expirará tres años después de la terminación del TLCAN de 1994" (párr. 3, hacia la p. 375) | **Confirmada**. El decreto entró en vigor "el primero de julio de dos mil veinte" y el Protocolo dice que entonces el T-MEC sustituye al TLCAN. [CÁLCULO] 1-jul-2020 + 3 años = 1-jul-2023. Los arbitrajes ya iniciados siguen (párrs. 4-5) |
| 16 | T-MEC 27.8.3 | "Ninguna Parte podrá recurrir al mecanismo de solución de controversias [...] por un asunto que surja conforme a los Artículos 27.6 (Aplicación y Observancia de las Leyes Contra la Corrupción) o 27.9 (Cooperación)" (p. 530) | **Confirmada**. Precisar: excluye 27.6 **y 27.9**. El resto del capítulo sí admite controversias, solo entre Partes y si afecta comercio o inversión (27.8.2) |
| 17 | T-MEC 22.2.4 | "Este Capítulo no aplica a la contratación pública." (p. 483) | **Confirmada** |

## Cambios sugeridos al mapa (no aplicados)

1. Pasar de [M] a [L]: Convención OCDE arts. 1, 2, 8 (y 12).
2. CFPOA: marcar el art. 3 como leído en XML oficial con corte 2025-07-24; dejar [M] que lo derogado fuera la facilitación; sustituir "cualquiera puede informar [M]" según la fila 3; dejar "sin prescripción" como [M].
3. ESTMA: la definición queda confirmada; matizar con el criterio de control y el reglamento no revisado.
4. 27.8.3: añadir 27.9.
5. "Qué leí en texto oficial" y "Hosts bloqueados": actualizar (la Convención OCDE completa está en el DOF del 27-sep-1999; la ficha de gob.mx es solo de una página).

## No se pudo establecer

- Texto de las Líneas Directrices de la OCDE.
- Reformas a CFPOA o ESTMA posteriores al 24-jul-2025.
- Actividades prescritas y umbrales en el reglamento de ESTMA.
- Régimen de prescripción en Canadá.
- Siguen [M], fuera de este encargo: FCPA, CNUCC, Convención Americana, Declaración ONU, Principios Rectores, CORE, PNC de Canadá, TIPAT caps. 16, 19 y 20 y su fecha de vigencia.

## Hosts bloqueados (no se rodearon)

- laws-lois.justice.gc.ca: página de verificación (403).
- www.oecd.org: página de verificación (403).
- legalinstruments.oecd.org: rechazado por el proxy.
- www.dof.gob.mx: error de certificado (se usó dof.gob.mx).

## Consultas que requieren trabajo manual

- Abrir en navegador CFPOA y ESTMA en Justice Laws, el reglamento de ESTMA y las Líneas Directrices (edición vigente).

Descargas: `/tmp/claude-0/s/835588926057/scratchpad/gto35/tratados37/`
