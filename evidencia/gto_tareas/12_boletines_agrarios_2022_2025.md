# Boletín Judicial Agrario, 2022 a la fecha (revisión del 23-dic-2026)

## Resultado
En los boletines 323 a 373 (marzo 2022 a noviembre 2026) no se localizó ninguna sentencia, punto resolutivo ni extracto sobre el gasoducto Tula–Villa de Reyes, el Ramal Salamanca o Transportadora de Gas Natural de la Huasteca. Por lo mismo no hay filas de sentencia (tribunal, expediente, contrato, vigencia, contraprestación, notario, escritura).

Esto se refiere solo al Boletín. No indica que los tribunales agrarios de Guanajuato o Querétaro no hayan validado convenios en el periodo: consta la sentencia 755/2025 del TUA 53, ya registrada en el expediente, que no aparece en estos boletines.

## Alcance (leído en la fuente) [OFICIAL]
- 51 boletines (323–373), 2,251 páginas. PDF oficiales: https://www.tribunalesagrarios.gob.mx/ta/docs/pub/bol/NNN.pdf
- Índice oficial: https://www.tribunalesagrarios.gob.mx/ta/?page_id=1027 (lista hasta el 373; 374 y 375 responden 404).
- Texto: capa de texto del PDF y, en páginas con poco texto, OCR en español (130-180 ppp). Las páginas con menos de 100 caracteres y contenido oscuro son portadas o contraportadas.
- La búsqueda fue automática por términos en todas las páginas, no lectura humana de cada una. El OCR puede fallar en palabras sueltas.

| Término | Resultado en 323–373 |
|---|---|
| gasoducto | 0 páginas |
| "gas natural" | 0 páginas |
| Transportadora de Gas (Natural) | 0 páginas |
| LPSTGN | 0 páginas |
| "servidumbre voluntaria" | 0 páginas |
| Huasteca | 1 página: boletín 341 (sep-2023), p. 13, acuerdo sobre la sede del TUA 43 (Huasteca Potosina). No es del ducto |
| "Ley de Hidrocarburos" | solo boletín 361 (oct-2025), pp. 80, 83 y 85 (páginas del PDF), en listas de normativa. No es una sentencia |

"Servidumbre" (sin "voluntaria") sí aparece: tesis sobre servidumbre legal de paso para energía eléctrica (327), fórmulas de dotación de tierras y concesiones de aguas. Ninguna es de este ducto.

## Cronología de hechos útiles
| Fecha | Hecho | Fuente | Etiqueta |
|---|---|---|---|
| mar-2022 a nov-2026 | Boletines 323–373 sin casos del ducto | PDF citados arriba | [OFICIAL] leído (búsqueda por términos) |
| dic-2022 | El expediente ya cita el acuerdo 26/2022 (DOF 16-dic-2022), que cambió la competencia territorial de los distritos 11, 42 y 53 | Texto de la sentencia 755/2025 (copia de tercero ya en el repositorio) | [SIN VERIFICAR] no releído en fuente oficial |
| s. f. | Sedes: TUA 11 Guanajuato, TUA 53 Celaya, TUA 42 Querétaro | https://www.tribunalesagrarios.gob.mx/ta/?page_id=394 | [OFICIAL] leído |

## Método de acceso (para otros agentes)
El intermedio se baja por túnel CONNECT: `curl -p -x "$HTTPS_PROXY" -o int.der http://cacerts.rapidssl.com/RapidSSLTLSRSACAG1.crt`. Sin `-p` el proxy responde 405; por https el certificado de ese host no coincide con su nombre. Después: `openssl x509 -inform der`, sumar a ca-bundle.crt y usar `curl --cacert`. No se desactivó TLS.

## No se pudo establecer
- Si hay sentencias de 2022 en adelante de los distritos 11, 53 o 42 sobre el ducto, además de la 755/2025: el buscador de versiones públicas está bloqueado.
- Boletines de enero y febrero de 2022: el 322 es de oct-2021 y el 323 de mar-2022 (edición especial); no se localizó otro entre ambos.
- Boletines anteriores al 323 (2021 y antes): los cubre otro agente.

## Hosts bloqueados (403 del proxy; no se abrieron por otra vía)
- sga-tsa.tribunalesagrarios.gob.mx ("Versiones Públicas de Sentencias", el buscador).
- www.tribunalesunitarios.gob.mx (acuerdos de publicación diaria de los TUA).

## Consultas que requieren trabajo manual
1. En https://sga-tsa.tribunalesagrarios.gob.mx/public/ (o habilitando ese host y www.tribunalesunitarios.gob.mx): buscar en distritos 11, 53 y 42, de 2022 a la fecha, "Huasteca", "gas natural", "servidumbre voluntaria" y "artículo 137 Ley del Sector Hidrocarburos". Cotejar ahí el expediente 755/2025 y revisar expedientes cercanos presentados por la misma empresa.
2. En las listas diarias de acuerdos del TUA 53 y del TUA 11: expedientes de jurisdicción voluntaria promovidos por la empresa.

## Datos personales
No se copiaron datos de particulares.
