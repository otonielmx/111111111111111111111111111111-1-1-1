# 21. Fichas agrarias: ejidos de Guanajuato en el corredor (ramal Salamanca y tronco)

## Resumen
- 54 núcleos fichados, todos ejidos (ninguna comunidad agraria en la selección). Categoría v3: {'probable (puntos de diseño)': 30, 'solo atlas': 3, 'sin cruce': 1, '<500 m': 11, 'cruza (PI oficial)': 2, 'solo OSM': 6, 'solo interpolado': 1}. La geometría se está rehaciendo aparte; las categorías pueden cambiar.
- **No se obtuvo el padrón (PHINA)** de ningún núcleo: superficie oficial, número de ejidatarios, fecha de certificación y acciones inscritas quedan sin establecer. La clave viene de la capa cartográfica (perimetrales RAN republicados por SEMARNAT), no cotejada contra el padrón.
- **2015 a 23-12-2026: ningún título del DOF leído registra expropiación a ninguno de estos 54 ejidos**, ni decreto de expropiación en Guanajuato ligado a este gasoducto. Ausencia en el DOF no descarta dominio pleno, servidumbre, ocupación previa ni cambio de destino (no se publican ahí).
- Antecedente de ductos: **Valtierrilla** tiene franja de Pemex para el Gasoducto México-Salamanca; **San Pedro Tenango el Nuevo**, del oleoducto Poza Rica-Salamanca. Son de Pemex, no de TGNH.
- Único núcleo con asamblea documentada sobre este ducto: **San Pedro** (San Diego de la Unión), 5-jun-2017.

## Método y cómo leer
- DOF: se descargaron los títulos diarios de [sidof.segob.gob.mx](https://sidof.segob.gob.mx) del 01-02-1917 al 23-12-2026 (lunes a sábado, sin errores de descarga) y se filtraron los que dicen Guanajuato/Gto, gasoducto o Huasteca. La fecha es la de **publicación**, no la de la resolución ni la de ejecución. El enlace abre la nota; en las dotaciones leí el título, no el texto. En expropiaciones con texto disponible leí extractos del destino.
- † = el título no dice municipio: **posible homónimo**, falta segundo dato. Quedan confirmados por el decreto que recita la dotación (tabla final) San Cayetano, Tenería, Franco, Las Palomas (fallo de 20-08-1936) y Sarabia.
- Cifras de superficie expropiada tal cual (formato hectáreas-áreas-centiáreas).
- ha [CÁLCULO] = área del polígono en UTM 14N calculada por otro proceso (mapas/ejidos/ejidos_corredor.csv); **no es superficie legal**. «Procede/FANAR» es el atributo de programa de esa capa, sin fecha.
- Fuentes de la columna de cruce: mapas/ejidos/ejidos_gto_cruce_v3.csv y ejidos_corredor.csv. Ningún «probable» acredita parcela afectada.

## Fichas

### Apaseo el Alto

| Núcleo (ejido) y clave | Cruce v3 (capa previa) / m / dist. mín. | ha [CÁLCULO] · programa | Publicación en DOF de dotación u origen [OFICIAL, solo título] | Expropiaciones halladas en DOF, todas anteriores a 2015 [OFICIAL] | Mención en papeles del ducto u otras notas |
|---|---|---|---|---|---|
| EL SABINO<br>1114109621774465 | probable (puntos de diseño) (probable) / 938 / 0 | 1108.9 · Procede | Dot. [31-01-1930](https://sidof.segob.gob.mx/notas/4449020)† y [18-10-1940](https://sidof.segob.gob.mx/notas/4552819)† (dos fallos homónimos); amp. [03-11-1941](https://sidof.segob.gob.mx/notas/4475512)† | — | — |
| ESTANCIA DE ESPEJO<br>1114109621774502 | solo atlas (probable) / 1728 / 0 | 673.7 · Procede | Dot. [29-03-1938](https://sidof.segob.gob.mx/notas/4428592)†; amp. [17-11-1952](https://sidof.segob.gob.mx/notas/4577601); división [07-02-1953](https://sidof.segob.gob.mx/notas/4589290) | — | Expediente: queda respaldado solo por la capa estatal |
| SAN ANTONIO CALICHAR<br>1114109621774802 | probable (puntos de diseño) (probable) / 3703 / 0 | 1184.2 · Procede | Dot. [04-10-1937](https://sidof.segob.gob.mx/notas/4555783)†; división con San Nicolás [27-07-1962](https://sidof.segob.gob.mx/notas/4678401) | — | — |
| SAN BARTOLOME AGUASCALIENTES<br>1114109621774831 | probable (puntos de diseño) (probable) / 5053 / 0 | 1395.1 · Procede | Dot. [04-04-1924](https://sidof.segob.gob.mx/notas/4570825) (título: «San Bartolo o San Bartolomé»)†; amp. [04-08-1941](https://sidof.segob.gob.mx/notas/4452156)†; división [24-07-1953](https://sidof.segob.gob.mx/notas/4620385) | — | — |
| SAN NICOLAS Y SU ANEXO SAN VICENTE<br>1114109621774924 | probable (puntos de diseño) (probable) / 487 / 0 | 554.8 · Procede | Surge de división de San Antonio Calichar [27-07-1962](https://sidof.segob.gob.mx/notas/4678401) | — | — |

### Apaseo el Grande

| Núcleo (ejido) y clave | Cruce v3 (capa previa) / m / dist. mín. | ha [CÁLCULO] · programa | Publicación en DOF de dotación u origen [OFICIAL, solo título] | Expropiaciones halladas en DOF, todas anteriores a 2015 [OFICIAL] | Mención en papeles del ducto u otras notas |
|---|---|---|---|---|---|
| AMECHE<br>1114109621775054 | solo atlas (a menos de 500 m) / 2130 / 0 | 729.1 · Procede | Dot. [22-09-1927](https://sidof.segob.gob.mx/notas/4562435)† / [21-04-1933](https://sidof.segob.gob.mx/notas/4455761)†; amp. [06-08-1948](https://sidof.segob.gob.mx/notas/4482276); 2.ª [03-05-1968](https://sidof.segob.gob.mx/notas/4811676) | Ninguno hallado. Ojo: el decreto de 2016 es de CALERAS de Ameche, otro núcleo | — |
| EL JOCOQUI<br>1114109621775446 | probable (puntos de diseño) (probable) / 850 / 0 | 1441.6 · Procede | Dot. [23-01-1936](https://sidof.segob.gob.mx/notas/4452201)† | — | — |
| EL NACIMIENTO<br>1114109621775259 | probable (puntos de diseño) (probable) / 1496 / 0 | 308.2 · Procede | No asignable: [08-08-1927](https://sidof.segob.gob.mx/notas/4553018)† o [09-02-1935](https://sidof.segob.gob.mx/notas/4422599)†; hay homónimo en Salamanca | — | — |
| EL VICARIO<br>1114109621775371 | probable (puntos de diseño) (probable) / 169 / 0 | 990.0 · Procede | Dot. [13-10-1936](https://sidof.segob.gob.mx/notas/4494971)†; amp. [13-04-1953](https://sidof.segob.gob.mx/notas/4599930) | — | — |
| MAGDALENA DE LAS SALINAS<br>1114109621775530 | sin cruce (no) / 0 / 1087 | 320.8 · Procede | Solo [accesión de aguas, 30-07-1994](https://sidof.segob.gob.mx/notas/4721185) | — | Solo lo toca la línea del atlas donde difiere de ASEA |
| SAN CRISTOBAL<br>1114109621775762 | solo atlas (a menos de 500 m) / 1805 / 0 | 656.7 · Procede | No asignable (varios homónimos: [1930](https://sidof.segob.gob.mx/notas/4444795), [ene-1937](https://sidof.segob.gob.mx/notas/4512938), [dic-1937](https://sidof.segob.gob.mx/notas/4566996)) | — | — |
| SAN PEDRO TENANGO EL NUEVO<br>1114109621775856 | probable (puntos de diseño) (probable) / 2087 / 0 | 802.2 · Procede | Dot. [05-07-1919](https://sidof.segob.gob.mx/notas/4514338); restitución [19-07-1950](https://sidof.segob.gob.mx/notas/4613495) | Pemex 1-45-92 ha, [01-10-1979](https://sidof.segob.gob.mx/notas/4839114) (según el decreto de 1989, Oleoducto Poza Rica-Salamanca); autopista Querétaro-Celaya 6-23-45 ha, [23-10-1989](https://sidof.segob.gob.mx/notas/4832459); regularización (CORETT) 3-31-39.31 ha, [13-05-1996](https://sidof.segob.gob.mx/notas/4883878) | — |
| SAN PEDRO TENANGO EL VIEJO<br>1114109621775874 | <500 m (a menos de 500 m) / 0 / 20 | 1540.1 · Procede | Dot. [10-07-1919](https://sidof.segob.gob.mx/notas/4515113); amp. [01-07-1937](https://sidof.segob.gob.mx/notas/4542030)†; restitución [19-07-1950](https://sidof.segob.gob.mx/notas/4613507); división [11-12-1973](https://sidof.segob.gob.mx/notas/4649289) | — | — |
| SEGREGACION EL NACIMIENTO<br>1122079770650605 | <500 m (a menos de 500 m) / 0 / 380 | 150.2 · Procede | No localizada | — | — |
| TLALPAN<br>1114109621776042 | <500 m (a menos de 500 m) / 0 / 158 | 442.4 · Procede | No localizada | — | — |
| VILLA DE APASEO<br>1114109621775091 | probable (puntos de diseño) (probable) / 3387 / 0 | 2361.5 · Procede | Publicación no identificada con certeza (hay [división del «poblado Apaseo», 24-06-1942](https://sidof.segob.gob.mx/notas/4524448)†) | [Solicitud de expropiación, 04-11-1986](https://sidof.segob.gob.mx/notas/4816743) («Apaseo el Grande, antes Villa de Apaseo»); sin decreto hallado | — |

### Celaya

| Núcleo (ejido) y clave | Cruce v3 (capa previa) / m / dist. mín. | ha [CÁLCULO] · programa | Publicación en DOF de dotación u origen [OFICIAL, solo título] | Expropiaciones halladas en DOF, todas anteriores a 2015 [OFICIAL] | Mención en papeles del ducto u otras notas |
|---|---|---|---|---|---|
| MOLINA<br>1114109621776786 | probable (puntos de diseño) (probable) / 1294 / 0 | 208.0 · Procede | Nace de la división de San Miguel Octopan, DOF [28-03-1953](https://sidof.segob.gob.mx/notas/4596883) (314-85-80 ha, 43 ejidatarios) | Regularización (CORETT) 6-15-58 ha, [20-02-2003](https://sidof.segob.gob.mx/notas/704942) | — |
| MORALITOS<br>1114109621776823 | probable (puntos de diseño) (probable) / 654 / 0 | 317.3 · Procede | Dot. [12-11-1935](https://sidof.segob.gob.mx/notas/4442902)†; amp. [10-01-1942](https://sidof.segob.gob.mx/notas/4488635)† | — | — |
| PLANCARTE<br>1114109621776842 | probable (puntos de diseño) (probable) / 1462 / 0 | 362.3 · Procede | Nace de la división de San Miguel Octopan, DOF [28-03-1953](https://sidof.segob.gob.mx/notas/4596883) (361-00-00 ha, 81). Hay además un fallo [01-04-1936](https://sidof.segob.gob.mx/notas/4463992)† a un «Plancarte», no conciliado | — | Conflicto de 2018-2020 en la COMUNIDAD Plancarte ([PRENSA], ya en evidencia); la prensa dice que ejidatarios vendieron tierras a la empresa (dicho de un tercero). Acta 30/2019 de Celaya cita Parcela 10 del ejido, asunto ajeno al ducto |
| PLANCARTE SEGREGACION SAN MIGUEL OCTOPAN<br>1114109621776880 | probable (puntos de diseño) (probable) / 1472 / 0 | 241.0 · Procede | Ver Plancarte ([título de 1974](https://sidof.segob.gob.mx/notas/4668911)); publicación propia no localizada | — | El conflicto de prensa no distingue entre los dos núcleos Plancarte |
| ROQUE<br>1114109621776981 | probable (puntos de diseño) (probable) / 2559 / 0 | 1187.9 · Procede | Nace de la división de San Miguel Octopan, DOF [28-03-1953](https://sidof.segob.gob.mx/notas/4596883) (343-08-00 ha, 41) | — | Prensa (2017) menciona la localidad Roque en la licencia |
| ROQUE II<br>1114109621777009 | <500 m (a menos de 500 m) / 0 / 155 | 337.1 · Procede | No localizada | — | — |
| SAN CAYETANO<br>1114109621777103 | <500 m (a menos de 500 m) / 0 / 346 | 232.6 · Procede | Dot. [28-11-1933](https://sidof.segob.gob.mx/notas/4487896)†; amp. [01-10-1937](https://sidof.segob.gob.mx/notas/4555528)† | SAHOP 2-07-59 ha, [12-03-1981](https://sidof.segob.gob.mx/notas/4628270); regularización [03-08-1989](https://sidof.segob.gob.mx/notas/4824393) (cifra impresa «5100-00 Has.», revisar); regularización 4-69-34.65 ha, [15-05-1996](https://sidof.segob.gob.mx/notas/4884375) | — |
| SAN ISIDRO DE ELGUERA<br>1114109621777212 | probable (puntos de diseño) (probable) / 674 / 0 | 241.6 · Procede | Dot. [05-08-1933](https://sidof.segob.gob.mx/notas/4469576) («Elguera»)†; división de Franco [23-10-1954](https://sidof.segob.gob.mx/notas/4508846) | SAHOP 5-83-38 ha, [09-07-1981](https://sidof.segob.gob.mx/notas/4669285); carretera México-Guadalajara 4-50-24.41 ha, [19-10-1987](https://sidof.segob.gob.mx/notas/4695267); dren de la zona de riego La Begoña 5-89-81.67 ha, [13-01-1999](https://sidof.segob.gob.mx/notas/4942854) | — |
| SAN JOSE DE GUANAJUATO<br>1114109621777249 | <500 m (a menos de 500 m) / 0 / 258 | 448.5 · Procede | Dot. [07-08-1937](https://sidof.segob.gob.mx/notas/4550942); división [11-07-1970](https://sidof.segob.gob.mx/notas/4690372) | SAHOP 13-01-48.65 ha, [13-04-1981](https://sidof.segob.gob.mx/notas/4639849) | — |
| SAN MIGUEL OCTOPAN Y ANEXOS<br>1114109621777361 | probable (puntos de diseño) (probable) / 2565 / 0 | 1090.7 · Procede | Restitución [20-10-1917](https://sidof.segob.gob.mx/notas/4448385); amp. [27-06-1936](https://sidof.segob.gob.mx/notas/4477558)†, [26-01-1949](https://sidof.segob.gob.mx/notas/4518393); división [28-03-1953](https://sidof.segob.gob.mx/notas/4596883) | Ferrocarril 6-47-23 ha, [17-10-1989](https://sidof.segob.gob.mx/notas/4831927); CORETT 13-61-30.78 ha, [11-02-1993](https://sidof.segob.gob.mx/notas/4717032); rectificación del río Querétaro 14-84-42.69 ha, [09-10-1997](https://sidof.segob.gob.mx/notas/4896874); CORETT 8-33-89 ha, [22-10-2010](https://sidof.segob.gob.mx/notas/5164404) | Acta 13/2019 del Comité de Transparencia de CFE: parcela 19, avalúo de 2011 para convenio con CFE Transmisión; el texto no la liga a este gasoducto |
| SANTA RITA<br>1114109621777529 | <500 m (a menos de 500 m) / 0 / 94 | 598.9 · Procede | Nace de la división de San Miguel Octopan, DOF [28-03-1953](https://sidof.segob.gob.mx/notas/4596883) (486-20-00 ha, 119) | CORETT 63-96-33 ha, [16-02-2001](https://sidof.segob.gob.mx/notas/770700) | Solo atlas donde difiere de ASEA |
| TENERIA DEL SANTUARIO<br>1114109621777603 | probable (puntos de diseño) (probable) / 1098 / 0 | 1028.7 · Procede | Dot. [05-12-1933](https://sidof.segob.gob.mx/notas/4489148)†; amp. [23-05-1947](https://sidof.segob.gob.mx/notas/4651521)† | Ferrocarril México-Guadalajara 12-48-07.28 ha, [23-12-1993](https://sidof.segob.gob.mx/notas/4816364); CORETT 11-28-70 ha, [02-05-1997](https://sidof.segob.gob.mx/notas/4877578) | Comunidad en el conflicto de 2019 ([PRENSA]) |
| YUSTIS<br>1114109621777659 | probable (puntos de diseño) (probable) / 1349 / 0 | 758.2 · Procede | Dot. [08-09-1931](https://sidof.segob.gob.mx/notas/4533828)†; amp. [23-07-1937](https://sidof.segob.gob.mx/notas/4548629)† | Carretera México-Guadalajara 10-24-15-63 ha (cifra como viene), [24-06-1976](https://sidof.segob.gob.mx/notas/4846975) | Prensa (2017) menciona la localidad Yustis en la licencia |

### Salamanca

| Núcleo (ejido) y clave | Cruce v3 (capa previa) / m / dist. mín. | ha [CÁLCULO] · programa | Publicación en DOF de dotación u origen [OFICIAL, solo título] | Expropiaciones halladas en DOF, todas anteriores a 2015 [OFICIAL] | Mención en papeles del ducto u otras notas |
|---|---|---|---|---|---|
| CERRO GORDO<br>1114109621796816 | probable (puntos de diseño) (probable) / 400 / 0 | 1819.4 · Procede | Dot. [13-08-1936](https://sidof.segob.gob.mx/notas/4482586)†; 2.ª amp. [28-08-1945](https://sidof.segob.gob.mx/notas/4538880)† | Gobierno Federal (carretera, pide SAHOP) 17-04-19.67 ha, [01-06-1979](https://sidof.segob.gob.mx/notas/4814553) | La zona El Divisador-Cerro Gordo aparece en boletines de 2017-2018 sobre el Centro Comunitario Digital (localidad, no ejido) |
| LOS AGUILARES<br>1114109621797136 | <500 m (a menos de 500 m) / 0 / 50 | 214.8 · Procede | Dot. [20-09-1946](https://sidof.segob.gob.mx/notas/4596148)†; amp. [11-03-1953](https://sidof.segob.gob.mx/notas/4594085) | Productora Nacional de Semillas [09-03-1966](https://sidof.segob.gob.mx/notas/4659241); carretera 6-28-37 ha, [05-01-1976](https://sidof.segob.gob.mx/notas/4834447) | — |
| SAN ISIDRO CERRO GORDO<br>1114109621797355 | probable (puntos de diseño) (probable) / 368 / 0 | 985.5 · Procede | Dot. [16-10-1934](https://sidof.segob.gob.mx/notas/4546494)†; amp. [26-06-1937](https://sidof.segob.gob.mx/notas/4540760)† | — | — |
| SAN RAFAEL CERRO GORDO<br>1114109621797493 | probable (puntos de diseño) (probable) / 1765 / 0 | 573.8 · Procede | Dot. [07-07-1938](https://sidof.segob.gob.mx/notas/4433093)† | Carretera México-Guadalajara 4.40-26 ha (así en el título), [25-04-1970](https://sidof.segob.gob.mx/notas/4674603) | — |
| VALTIERRILLA<br>1114109621797591 | probable (puntos de diseño) (probable) / 702 / 0 | 279.2 · Procede | Dot. [18-04-1952](https://sidof.segob.gob.mx/notas/4542221); 1.ª amp. [21-08-1985](https://sidof.segob.gob.mx/notas/4759129) | **Ducto de Pemex:** decretos posteriores citan 0-85-46.70 ha a Pemex para el **Gasoducto México-Salamanca** (decreto de 1976, [19-03-1976](https://sidof.segob.gob.mx/notas/4842985)). CFE 5-10-95 ha [03-03-1980](https://sidof.segob.gob.mx/notas/4849284); CFE, caminos a pozos de la termoeléctrica: 0-86-29.83 ha [29-10-1984](https://sidof.segob.gob.mx/notas/4695924) y 0-32-68 ha [01-08-1990](https://sidof.segob.gob.mx/notas/4669614); libramiento sur 3-92-69 ha [04-12-1992](https://sidof.segob.gob.mx/notas/4701636); CORETT 8-82-55.79 ha [29-04-1997](https://sidof.segob.gob.mx/notas/4877225); CFE, pozos de agua 0-09-15 ha [09-12-2005](https://sidof.segob.gob.mx/notas/2101619) | Colinda con la central CC Salamanca según la evaluación de CFE ([EMPRESA/OFICIAL] en evidencia); no acredita cruce |

### San Diego de la Unión

| Núcleo (ejido) y clave | Cruce v3 (capa previa) / m / dist. mín. | ha [CÁLCULO] · programa | Publicación en DOF de dotación u origen [OFICIAL, solo título] | Expropiaciones halladas en DOF, todas anteriores a 2015 [OFICIAL] | Mención en papeles del ducto u otras notas |
|---|---|---|---|---|---|
| SAN PEDRO<br>1114109621799520 | cruza (PI oficial) (sí) / 8471 / 0 | 2796.1 · FANAR | Dot. [20-02-1961](https://sidof.segob.gob.mx/notas/4597382); sentencias de ampliación [11-10-1995](https://sidof.segob.gob.mx/notas/4882904) y aguas [04-01-1995](https://sidof.segob.gob.mx/notas/4865687) | — | **Asamblea 5-jun-2017**: caminos en uso común, acceso al derecho de vía y cambio de uso de suelo (oficio ASEA/UGI/DGGPI/2272/2018). Es el único núcleo de Gto. con asamblea documentada |

### San José Iturbide

| Núcleo (ejido) y clave | Cruce v3 (capa previa) / m / dist. mín. | ha [CÁLCULO] · programa | Publicación en DOF de dotación u origen [OFICIAL, solo título] | Expropiaciones halladas en DOF, todas anteriores a 2015 [OFICIAL] | Mención en papeles del ducto u otras notas |
|---|---|---|---|---|---|
| ALVARO OBREGON<br>1114109621801683 | solo OSM (sí) / 7377 / 0 | 7754.5 · Procede | Dot. [28-01-1955](https://sidof.segob.gob.mx/notas/4531102) | Vía férrea 17-65-78 ha, [05-01-1976](https://sidof.segob.gob.mx/notas/4833492); **Pemex 35-22-46 ha**, [18-07-1979](https://sidof.segob.gob.mx/notas/4824991) (título sin destino; texto no disponible: no se afirma que sea ducto) | — |
| LA FRAGUA<br>1114109621801710 | solo OSM (sí) / 2226 / 0 | 1238.5 · Procede | Dot. [25-07-1939](https://sidof.segob.gob.mx/notas/4473863)† (hay otra La Fragua en el municipio de Guanajuato) | — | — |
| SAN DIEGO<br>1114109621801728 | solo OSM (sí) / 1343 / 0 | 1455.6 · Procede | Como «San Diego de las Trasquilas»: DOF [31-10-1936](https://sidof.segob.gob.mx/notas/4501208) (según decreto de 1985; correspondencia con el polígono sin verificar) | El DOF registra «San Diego de las Trasquilas», SJI: ferrocarril 20-19-54 ha, [19-07-1985](https://sidof.segob.gob.mx/notas/4747441) (correspondencia con este polígono sin verificar) | — |

### San Luis de la Paz

| Núcleo (ejido) y clave | Cruce v3 (capa previa) / m / dist. mín. | ha [CÁLCULO] · programa | Publicación en DOF de dotación u origen [OFICIAL, solo título] | Expropiaciones halladas en DOF, todas anteriores a 2015 [OFICIAL] | Mención en papeles del ducto u otras notas |
|---|---|---|---|---|---|
| EL VERGEL O VERGEL DE GUADALUPE<br>1122079769256873 | cruza (PI oficial) (sí) / 4364 / 0 | 3774.1 · Procede | Dot. [09-10-1952](https://sidof.segob.gob.mx/notas/4569297); sentencia [14-02-1995](https://sidof.segob.gob.mx/notas/4869208) | — | — |
| POZO HONDO<br>1114109621801919 | solo OSM (sí) / 2553 / 0 | 1814.0 · Procede | Dot. [07-10-1938](https://sidof.segob.gob.mx/notas/4439606)† | — | — |
| POZOS<br>1114109621801937 | solo OSM (sí) / 1946 / 0 | 1470.5 · Procede | Dot. [12-01-1973](https://sidof.segob.gob.mx/notas/4598111) | CFE (caseta retransmisora) 0-25-00 ha, [26-11-1992](https://sidof.segob.gob.mx/notas/4700121) | PO 2021: un edicto judicial cita una parcela 111 del ejido (ajeno al ducto) |
| SAN LUIS DE LA PAZ<br>1114109621801982 | solo OSM (sí) / 2986 / 0 | 813.3 · Procede | Dot. [20-06-1968](https://sidof.segob.gob.mx/notas/4818556) | No se hallaron decretos cuyo título nombre a este ejido (los de 1995 son de carretera en el municipio) | — |

### Santa Cruz de Juventino Rosas

| Núcleo (ejido) y clave | Cruce v3 (capa previa) / m / dist. mín. | ha [CÁLCULO] · programa | Publicación en DOF de dotación u origen [OFICIAL, solo título] | Expropiaciones halladas en DOF, todas anteriores a 2015 [OFICIAL] | Mención en papeles del ducto u otras notas |
|---|---|---|---|---|---|
| FRANCO<br>1114109621802277 | solo interpolado (no) / 1769 / 0 | 447.6 · Procede | Dot. [27-10-1934](https://sidof.segob.gob.mx/notas/4550085)†; división [23-10-1954](https://sidof.segob.gob.mx/notas/4508846); amp. [29-04-1959](https://sidof.segob.gob.mx/notas/4584916) | Ferrocarril 0-34-73 ha, [01-12-1993](https://sidof.segob.gob.mx/notas/4808083) | Solo lo toca el tramo interpolado |
| LAS PALOMAS<br>1114109621802339 | probable (puntos de diseño) (probable) / 1264 / 0 | 681.8 · Procede | Dos fallos†: [20-08-1936](https://sidof.segob.gob.mx/notas/4483373) y [12-11-1937](https://sidof.segob.gob.mx/notas/4562015) | Carretera [26-11-1973](https://sidof.segob.gob.mx/notas/4645756); ferrocarril 4-97-48 ha, [23-09-1997](https://sidof.segob.gob.mx/notas/4894937) | — |
| MANANTIALES<br>1114109621802512 | <500 m (a menos de 500 m) / 0 / 198 | 266.6 · Procede | Dot. 04-10-1937 ([fe de erratas 1951](https://sidof.segob.gob.mx/notas/4448580)); amp. [11-05-1955](https://sidof.segob.gob.mx/notas/4549700); 2.ª amp. por sentencia [20-10-1995](https://sidof.segob.gob.mx/notas/4883533) | — | — |
| RANCHO VIEJO<br>1123079739926031 | probable (puntos de diseño) (probable) / 782 / 0 | 176.7 · Procede | No asignable (homónimos) | — | Clave de padrón distinta de la serie (11230797...) |
| SAN ANTONIO DE LAS MARAVILLAS<br>1114109621802431 | probable (puntos de diseño) (probable) / 1773 / 0 | 183.5 · Procede | No asignable (homónimos «Maravillas») | — | — |
| SAN ANTONIO DE LOS MORALES<br>1114109621802449 | probable (puntos de diseño) (probable) / 3680 / 0 | 770.8 · Procede | Dot. [03-02-1937](https://sidof.segob.gob.mx/notas/4516440)†; amp. [02-12-1941](https://sidof.segob.gob.mx/notas/4481265)† | — | — |
| SANTIAGO CUENDA<br>1114109621802575 | <500 m (a menos de 500 m) / 0 / 243 | 1084.4 · Procede | Dot. [02-07-1928](https://sidof.segob.gob.mx/notas/4594068); amp. por sentencia [08-01-1996](https://sidof.segob.gob.mx/notas/4865028) | [31-12-1975](https://sidof.segob.gob.mx/notas/4831809) (título incompleto); ferrocarril 4-81-60.35 ha, [17-10-1989](https://sidof.segob.gob.mx/notas/4831922); carretera Celaya-Salamanca 2-72-82 ha, [31-12-1993](https://sidof.segob.gob.mx/notas/4819237) | — |

### Villagrán

| Núcleo (ejido) y clave | Cruce v3 (capa previa) / m / dist. mín. | ha [CÁLCULO] · programa | Publicación en DOF de dotación u origen [OFICIAL, solo título] | Expropiaciones halladas en DOF, todas anteriores a 2015 [OFICIAL] | Mención en papeles del ducto u otras notas |
|---|---|---|---|---|---|
| COLONIA 18 DE MARZO<br>1114109621808635 | probable (puntos de diseño) (probable) / 2387 / 0 | 768.3 · Procede | Dot. como «San Isidro o Los Gordos» [16-08-1934](https://sidof.segob.gob.mx/notas/4532041)† (equivalencia en [título de 1957](https://sidof.segob.gob.mx/notas/4511903)) | — | — |
| EL CARACOL<br>1114109621808653 | probable (puntos de diseño) (probable) / 2537 / 0 | 477.7 · Procede | Dot. [13-10-1936](https://sidof.segob.gob.mx/notas/4494955)† | [31-12-1975](https://sidof.segob.gob.mx/notas/4831791) (título sin destino) | — |
| MEXICANOS<br>1114109621808709 | probable (puntos de diseño) (probable) / 736 / 0 | 1894.2 · Procede | Dot. [08-01-1934](https://sidof.segob.gob.mx/notas/4496245)† | — | PO 2017: edicto cita parcela ejidal (ajeno al ducto) |
| SAN SALVADOR TORRECILLAS<br>1114109621808736 | <500 m (a menos de 500 m) / 0 / 31 | 797.7 · Procede | Dot. [05-11-1936](https://sidof.segob.gob.mx/notas/4502720)†; [07-08-1943](https://sidof.segob.gob.mx/notas/4580571) («Torrecillas»)† | Carretera México-Guadalajara 24-30-00 ha, [05-01-1976](https://sidof.segob.gob.mx/notas/4833608) | Solo atlas donde difiere de ASEA |
| SARABIA<br>1114109621808802 | probable (puntos de diseño) (probable) / 1767 / 0 | 2714.6 · Procede | Dot. [03-12-1934](https://sidof.segob.gob.mx/notas/4556669)†; amp. [11-06-1937](https://sidof.segob.gob.mx/notas/4536049)† | Carretera 13-02-19 ha, [04-02-1972](https://sidof.segob.gob.mx/notas/4797087); Campo Militar 16-B 132-02-88 ha, [29-04-1993](https://sidof.segob.gob.mx/notas/4733786); ferrocarril 9-48-60 ha, [05-09-1996](https://sidof.segob.gob.mx/notas/4898574) | — |

## Cifras de la dotación original que recitan decretos expropiatorios [OFICIAL, extracto leído en DOF]
No son el padrón actual: son superficie y «capacitados» de la resolución histórica.

| Núcleo | Resolución / publicación DOF | ha (formato del decreto) | Beneficiados | Decreto que lo recita |
|---|---|---|---|---|
| San Pedro Tenango el Nuevo | 6-jun-1919 / 5-jul-1919 | 761-00-00 | 287 | [1989](https://sidof.segob.gob.mx/notas/4832459) |
| San Cayetano | 20-oct-1933 / 28-nov-1933 | 220-00-00 | 20 | [1996](https://sidof.segob.gob.mx/notas/4884375) |
| Tenería del Santuario | 3-nov-1933 / 5-dic-1933 | 1,027-40-00 | 143 | [1993](https://sidof.segob.gob.mx/notas/4816364) |
| Franco | 18-ago-1934 / 27-oct-1934 | 1,147-41-33 | 112 | [1993](https://sidof.segob.gob.mx/notas/4808083) |
| Sarabia | 29-oct-1934 / 3-dic-1934 | 2,282-00-00 | 304 | [1993](https://sidof.segob.gob.mx/notas/4733786) |
| Las Palomas | 24-jun-1936 / 20-ago-1936 | 736-60-00 | 57 | [1997](https://sidof.segob.gob.mx/notas/4894937) |
| San Diego (de las Trasquilas), SJI | ago-1936 / 31-oct-1936 | 1,480-00-00 | 51 | [1985](https://sidof.segob.gob.mx/notas/4747441) |
| Santiago Cuenda | 12-abr-1928 / 2-jul-1928 | 942-40-99 | 244 | [1989](https://sidof.segob.gob.mx/notas/4831922) |
| Valtierrilla | 19-sep-1951 / 18-abr-1952 | 250-40-00 | 23 | [1990](https://sidof.segob.gob.mx/notas/4669614) |
| Pozos | 19-jul-1971 / «12-ene-1937» (sic; el título hallado es de 12-ene-1973) | 1,451-00-00 | 134 | [1992](https://sidof.segob.gob.mx/notas/4700121) |
| San Miguel Octopan | 4-oct-1917 / 20-oct-1917 | 877-80-50 | 237 (el decreto de 2001 dice 149) | [1989](https://sidof.segob.gob.mx/notas/4831927) |
| San Isidro de Elguera (división de Franco) | DOF 23-oct-1954 (otro decreto da 18-ene-1957) | 232-73-50 | 29 | [1987](https://sidof.segob.gob.mx/notas/4695267) |
| Molina, Roque, Plancarte, Santa Rita (división de Octopan) | 29-oct-1952 / 28-mar-1953 | ver tablas | ver tablas | [2003](https://sidof.segob.gob.mx/notas/704942), [2001](https://sidof.segob.gob.mx/notas/770700) |

## Cronología de hechos ligados a este ducto y a estos núcleos
| Fecha | Hecho | Quién | Monto | Fuente | Etiqueta |
|---|---|---|---|---|---|
| 24-ene-2017 / 30-ene-2026 | Servidumbre sobre una parcela ejidal de Guanajuato (ejido testado) calificada como legal; no asignable a ningún núcleo | TUA Distrito 53, exp. 755/2025 | testado | copia de tercero, ya en el expediente (sec. 5 untricies); no releída | [SIN VERIFICAR] |
| 5-jun-2017 | Asamblea del ejido San Pedro autoriza caminos en uso común, acceso al derecho de vía y trámite de cambio de uso de suelo | Ejido; citada por ASEA | no consta | oficio ASEA/UGI/DGGPI/2272/2018 (evidencia/guanajuato/) | [OFICIAL], resumen de acta en el oficio; ya constaba |
| 2017 | El presidente municipal de Juventino Rosas señaló que el acuerdo por los terrenos fue «de forma personal con cada ejidatario», ante notario (no nombra ejido) | Presidente municipal, cabildo | no consta | Acta 62/2017 (evidencia/juventino_rosas/) | [OFICIAL], texto OCR; ya en repositorio |
| 24-abr-2018 a 2021 | Conflicto en Plancarte y comunidades vecinas (Tenería del Santuario entre ellas); el director municipal señaló en ene-2021 que estaba solventado | Vecinos, Ayuntamiento, empresa | no consta | evidencia/municipios_gto/celaya_informe.md | [PRENSA]; ya constaba |

## Indicios de parcelas fuera del régimen ejidal (no son acciones del ducto)
En un conjunto de 7,144 PDF del Periódico Oficial ya descargados por otros agentes (cobertura no verificada) aparecen parcelas de Cerro Gordo, Las Palomas, Elguera, Tenería del Santuario y San Luis de la Paz en edictos o actos municipales (algunas con folio real registral). Sugiere parcelas en tráfico civil, pero **no acredita fecha ni acuerdo de dominio pleno**. Ejemplo sin particulares: parcela 200 de Tenería del Santuario, bien municipal donado al Estado ([PO 169, 3.ª parte, 21-10-2016, p. 2](https://periodico.guanajuato.gob.mx/downloadfile?dir=anio_2016&file=PO_169_3ra_Parte_20161021_1930_6.pdf)) y revertido ([PO 55, 2.ª parte, 15-03-2024, p. 27](https://periodico.guanajuato.gob.mx/downloadfile?dir=anio_2024&file=PO_55_2da_Parte_20240315.pdf)) [OFICIAL, extracto de texto]. En el mismo conjunto, ninguna página con «gasoducto» o «TransCanada» menciona ejido del ducto (la única coincidencia es de otra empresa, Gasoductos del Bajío).

## Otros decretos 2015+ en la zona (no son de estos núcleos ni de ductos)
- [05-09-2016, Caleras de Ameche](https://sidof.segob.gob.mx/notas/5451055) (112-39-98.566 ha) y [La Norita](https://sidof.segob.gob.mx/notas/5451056) (4-57-77.960 ha), Apaseo el Grande: pide el Gobierno del Estado, reservas industriales. [OFICIAL, extracto leído]. En el CSV v3 ambos quedan «sin cruce».
- [28-02-2017, ejido Ciudad de Celaya](https://sidof.segob.gob.mx/notas/5473229) (7-27-50 ha): planta de tratamiento de aguas, pide el Ayuntamiento. [OFICIAL, extracto leído]

## No se pudo establecer
- Para los núcleos: nombre oficial y clave en PHINA, superficie oficial, ejidatarios, fecha de certificación, dominio pleno, cambios de destino, asambleas de formalidades especiales 2015+ (salvo San Pedro).
- Qué ejidos del ramal cruza realmente la obra construida; contraprestaciones.
- Destino de la expropiación a Pemex en Álvaro Obregón (1979) y texto de varios decretos 1976-1981 (sin texto en la API; solo imagen).
- Dotación de: Segregación El Nacimiento, Tlalpan, Roque II, y las marcadas «no asignable».
- Los títulos del DOF no permiten asegurar que la lista de decretos sea completa (títulos abreviados, cambios de nombre del ejido, decretos que no lo nombran en el título).

## Hosts bloqueados
- Proxy (403, no se abrieron por otra vía): phina.ran.gob.mx, datos.ran.gob.mx, dof.gob.mx (se usó sidof.segob.gob.mx, sistema oficial del DOF), historico.datos.gob.mx, repodatos.atdt.gob.mx, geomaticasig1.semarnat.gob.mx, www.diputados.gob.mx, www.nexi.go.jp.
- ran.gob.mx y www.ran.gob.mx: el túnel abre y la conexión se corta (reset). www.datos.gob.mx: 403 del propio sitio (Akamai). No se intentó rodearlos.
- El buscador de texto de SIDOF devolvió 0 resultados a todo; por eso se recorrió día por día. backperiodico.guanajuato.gob.mx responde, pero su búsqueda no filtra por texto y el detalle de sumarios pide autorización (401).

## Consultas que requieren trabajo manual
1. PHINA (phina.ran.gob.mx), por cada clave de las tablas: superficie, sujetos, certificación e historial de acciones (dominio pleno, expropiación). O permitir phina y datos.ran en la red.
2. Delegación del RAN en Guanajuato / Registro Agrario: actas de asamblea inscritas 2016-2023 e inscripciones de servidumbre a favor de Transportadora de Gas Natural de la Huasteca.
3. TUA Distrito 53: listas de acuerdos 2017-2026 con la empresa como parte.
4. DOF impreso: texto de los decretos de 1976 (Valtierrilla) y 1979 (Álvaro Obregón, San Pedro Tenango el Nuevo), y verificar homónimos (†) con la resolución completa.
5. Estudio de impacto ambiental 13HI2016G0024 (tenencia de la tierra del ramal).

## Descargas
En gto35/21_dl/: dof_gto.jsonl (títulos filtrados del DOF), n_*.txt (textos de decretos), po_hits.jsonl, scripts.
