# 43. Nuevo OCR de las actas ilegibles de los Apaseos (corte 23-dic-2026)

## Resultado principal
El Acta CV de Apaseo el Alto (23-mar-2018), antes ilegible (42 de 42 páginas), registra que el ayuntamiento autorizó recibir una donación de Transportadora de Gas Natural de la Huasteca (TGNH): dos sillas de ruedas, cinco andaderas y una ambulancia. No estaba en el expediente. El acta acredita el anuncio y la autorización, no la entrega. No asienta monto. Que sea posterior al permiso de uso de suelo (31-mar-2017) no prueba relación entre ambos actos.

## Hallazgos
| Fecha | Hecho (cita literal) | Acta y página del PDF | Enlace | Etiqueta |
|---|---|---|---|---|
| 14-jun-2016 | El cabildo de Apaseo el Grande trata la compra de una ambulancia: "se adquiera una ambulancia de las ganancias de la feria de San Juan" (cita del acuerdo según OCR, no cotejada en imagen). No menciona empresa del ducto | AG 027, pp. 2-3 | https://apaseoelgrande.gob.mx/wp-content/transparencia/XVIII/2015-2018/2016/ACTA%20No%20027%20ORD%2814-JUN-16%29.pdf | [OFICIAL] leído en OCR |
| 20-dic-2017 | Pronóstico de ingresos 2018 de Apaseo el Grande: partida "Donativos Ambulancia de Protección Civil", 0.00. No nombra donante | AG 071, p. 3 | https://apaseoelgrande.gob.mx/wp-content/transparencia/XVIII/2015-2018/2017/ACTA_No_071_ORD%2820-DIC-17%29.pdf | [OFICIAL] cotejado en imagen |
| 23-mar-2018 | Secretario del Ayuntamiento (Javier Girón Arzate): "La empresa Transportadora de Gas Natural de la Huasteca, S. de R.L. de C.V., hará una donación al Municipio [...] consistente en dos sillas de ruedas, cinco andaderas y una ambulancia" | AA CV, p. 4 | https://drive.google.com/file/d/1lsDmFkXRorDbAzUTc8C1OqRJocpe49mH/view | [OFICIAL] cotejado en imagen |
| 23-mar-2018 | Acuerdo 5, unanimidad de los presentes: autoriza al presidente municipal Miguel Ángel Sánchez Escutia a recibir "el proyecto de inversión social correspondiente a dos sillas de ruedas, cinco andaderas para adulto y una ambulancia", y a celebrar convenios o contratos con TGNH | AA CV, p. 4 | https://drive.google.com/file/d/1lsDmFkXRorDbAzUTc8C1OqRJocpe49mH/view | [OFICIAL] cotejado en imagen |
| 23-mar-2018 | Regidora Alejandra Álvarez Aguirre (el acta dice "Regidora Alejandra"): "agradecerle a la empresa por la donación de la ambulancia y los insumos que nos están proporcionando" | AA CV, p. 4 | https://drive.google.com/file/d/1lsDmFkXRorDbAzUTc8C1OqRJocpe49mH/view | [OFICIAL] cotejado en imagen |
| 29-jul-2019 | Condición general para dividir un predio: acatar restricciones por "ductos de PEMEX, ductos de gas natural". No nombra a TGNH ni este ducto | AA XLII, p. 38 | https://drive.google.com/file/d/1hbuJKs6LYRJLRXWbD1_GdjWbkG17g4GR/view | [OFICIAL] leído en OCR |
| ago-sep 2019 | Primer informe de gobierno (anexo): gestiones para que dos mujeres recibieran "la beca \"TransCanada\" por la cantidad de $20,000.00 cada una, recurso estatal" | AA XLVIII (sesión 30-ago-2019), parte 2, p. 29 (folio impreso 26) | https://drive.google.com/file/d/1T4ncY0gJZ4pzaRk0-AJoly_SfwkgS66K/view | [OFICIAL] cotejado en imagen |
| ago-sep 2019 | Mismo informe: "Después de seis años, se adquirió una nueva ambulancia [...] con una inversión de $ 1,159,000.00". No dice que sea la de TGNH ni menciona la donación | misma acta, p. 46 (folio 43) | https://drive.google.com/file/d/1T4ncY0gJZ4pzaRk0-AJoly_SfwkgS66K/view | [OFICIAL] cotejado en imagen |

Términos sin hallazgo ligado al ducto en estas 183 actas:
- "TC Energía", "TGNH": nada. "Transportadora"/"Huasteca": solo el Acta CV.
- "gasoducto": AA XXIV (10-mar-2016), parte 1 (pp. 51 y 67) y parte 2 (p. 2; el archivo se llama "PARTE 2016"), en diagnósticos de planeación; las pp. 51 y 67 dicen que es de Pemex.
- "servidumbre", "derecho de vía", "licencia de construcción", "uso de suelo": las apariciones que revisé en extracto son de predios, caminos, tarifas, gasolineras o gas L.P. No revisé una por una las de "licencia de construcción" y "uso de suelo" sin las palabras gas, ducto o industrial cerca.
- "notario": hay menciones (83 pasajes en el conjunto); ninguna página con términos del ducto o la empresa trae notario. No las leí una por una.
- "donativo"/"donación": muchas (predios, presupuesto, políticas de apoyo). Busqué las que aparecen cerca de "empresa"; solo la del Acta CV es de TGNH. No leí todos los pasajes.

## Calidad antes y después
"Legible" = la misma regla del informe 35 (al menos 20 palabras y 15 % de palabras funcionales). Las tablas de presupuesto suelen reprobar aunque se lean. "Con texto" = al menos 8 palabras funcionales.

| Municipio | Actas | Páginas | Legibles antes | Legibles después | Con texto antes | Con texto después |
|---|---|---|---|---|---|---|
| Apaseo el Alto | 170 | 6360 | 138 (2 %) | 4403 (69 %) | 5293 (83 %) | 5891 (93 %) |
| Apaseo el Grande (incluye 066 y 071) | 13 | 355 | 100 (28 %) | 272 (77 %) | 310 (87 %) | 351 (99 %) |

El "con texto antes" alto se debe a que la regla es laxa: el OCR de lado producía basura con palabras cortas.

### Método y límites
- Orientación por OSD de tesseract; donde fallaba, prueba de 0/90/180/270. Idioma spa.
- **Desviación del encargo:** por la carga de la máquina, solo 2,019 páginas quedaron a 300 ppp. Las otras 4,696 se reconocieron a 150 ppp (orientación heredada de la misma acta y verificada por resultado). Después repetí a 300 ppp las que tenían algún término buscado. Una comparación en una sola página dio 153 de 160 palabras coincidentes entre 150 y 300 ppp; no es una medida general.
- Falló al menos un intento por tiempo límite (AA XVII de 31-dic-2018, parte 1, p. 30); la página se rehízo en la pasada rápida.
- Sellos, firmas, manuscritos, planos, fotos y tablas de letra muy chica pueden no reconocerse.

## Las dos actas truncadas (066 y 071)
- Se volvieron a bajar de la dirección oficial, una petición cada una, el 23-dic-2026 10:39 UTC: HTTP 200, mismo tamaño y misma huella que la copia previa (066: 6,782,976 bytes, SHA-256 c40d88f5...; 071: 20,856,832 bytes, SHA-256 6f06bd49...). El archivo publicado está truncado; no fue falla de la descarga.
- Recuperé las imágenes incrustadas: 7 páginas de la 066 y 20 de la 071 (la última de cada una, incompleta). No se sabe cuántas páginas tiene el original.
- 066 (15-nov-2017): https://apaseoelgrande.gob.mx/wp-content/transparencia/XVIII/2015-2018/2017/ACTA_No_066_ORD%2815-NOV-17%29.pdf
- 071 (20-dic-2017): https://apaseoelgrande.gob.mx/wp-content/transparencia/XVIII/2015-2018/2017/ACTA_No_071_ORD%2820-DIC-17%29.pdf
- En las órdenes del día legibles no hay punto sobre el ducto o la empresa. Ambas incluyen "Asuntos generales", que no quedó en lo recuperado (en la 071 solo se ve el inicio y anexos). **No se puede afirmar "sin mención".**

## Afirmaciones previas
### Se corrigen
| Afirmación | Dónde | Corrección |
|---|---|---|
| "Ningún donativo ligado al ducto o la empresa" en actas de Apaseo el Alto; "sin donativo atribuible al ducto" | expediente, sección 5 quinquagies (aprox. líneas 1406-1409) | Falso: Acta CV, 23-mar-2018 |
| "El ducto o la empresa aparecen solo en las tres actas ya conocidas" | expediente, aprox. línea 1450 | Hay al menos una más: CV. Además, beca "TransCanada" en el informe anexo al Acta XLVIII de 2019 |
| "TransCanada solo en la CXXV" (actas oct-2015 a 2018 sí se sostiene para ese nombre; para el periodo 2018-2021 no) | evidencia/gto_tareas/42_apaseo_el_alto_sitio.md y apaseos_informe.md | TransCanada aparece también en 2019 (XLVIII, parte 2); la transportadora, en la CV de 2018 |
| La ambulancia consta solo como "gestión para la donación" (CXXV) | expediente, aprox. líneas 1264 y 2028 | Antes, el 23-mar-2018, el cabildo ya había autorizado recibirla. La entrega sigue sin acreditarse |

### Quedan confirmadas (solo sobre el texto reconocido)
- Apaseo el Grande, las 11 actas con OCR malo: sin gasoducto, TGNH, TransCanada ni donativo de empresa del ducto. Quedan 4 páginas sin texto.
- Apaseo el Alto, las otras actas del lote: no hallé licencia ni permiso adicional para el ducto, ni otro donativo de TGNH o TransCanada.

### No se pueden afirmar
- Actas 066 y 071 de Apaseo el Grande (truncadas).
- Las 469 páginas de Apaseo el Alto y 4 de Apaseo el Grande sin texto (lista por acta abajo). Una muestra de 24 miniaturas del Alto mostró firmas, planos, fotos, hojas casi vacías y tablas de letra chica.
- "Sin mención" es por búsqueda de términos, no lectura íntegra.
- Actas fuera de este lote (las que ya se leían) no se repasaron.

## No se pudo establecer
- Si la ambulancia, sillas y andaderas de TGNH se entregaron, cuándo, su valor individual o el convenio firmado.
- Si la ambulancia comprada en 2019 tiene relación con la donación: el informe dice "se adquirió".

## Hosts bloqueados
Ninguno que afectara esta tarea.

## Consultas que requieren trabajo manual
- Pedir o conseguir copia completa de las actas 066 y 071.
- Buscar convenio de donación, acta de entrega y alta en inventario de la ambulancia de TGNH (marzo de 2018 en adelante).

## Archivos
- Texto por acta: /tmp/claude-0/s/835588926057/scratchpad/gto35/43_ocr/<nombre del PDF>.txt (con marcas de página)
- Calidad: /tmp/claude-0/s/835588926057/scratchpad/gto35/43_ocr/_calidad.csv
- Scripts: /tmp/claude-0/s/835588926057/scratchpad/gto35/43_scripts/

## Anexo: calidad por acta
Porcentaje de páginas legibles antes y después; "sin texto" = número de páginas sin texto reconocible (números de página en _calidad.csv).

| Mun. | Acta (nombre del PDF) | Págs. | Antes % | Después % | Sin texto |
|---|---|---|---|---|---|
| Grande | [ACTA_No_019_EXT_28-MAR-19](https://apaseoelgrande.gob.mx/wp-content/transparencia/XVIII/2018-2021/2019/ACTA_No_019_EXT%2828-MAR-19%29.pdf) | 26 | 31 | 85 | 0 |
| Grande | [ACTA_No_022_ORD_26-ABR-19](https://apaseoelgrande.gob.mx/wp-content/transparencia/XVIII/2018-2021/2019/ACTA_No_022_ORD%2826-ABR-19%29.pdf) | 26 | 31 | 62 | 0 |
| Grande | [ACTA_No_026_ORD_07-JUN-19](https://apaseoelgrande.gob.mx/wp-content/transparencia/XVIII/2018-2021/2019/ACTA_No_026_ORD%2807-JUN-19%29.pdf) | 34 | 38 | 74 | 0 |
| Grande | [ACTA_No_027_ORD_14-JUN-16](https://apaseoelgrande.gob.mx/wp-content/transparencia/XVIII/2015-2018/2016/ACTA%20No%20027%20ORD%2814-JUN-16%29.pdf) | 38 | 26 | 79 | 0 |
| Grande | [ACTA_No_028_ORD_13-JUL-19](https://apaseoelgrande.gob.mx/wp-content/transparencia/XVIII/2018-2021/2019/ACTA_No_028_ORD%2813-JUL-19%29.pdf) | 34 | 32 | 65 | 1 |
| Grande | [ACTA_No_034_ORD_13-SEPT-16](https://apaseoelgrande.gob.mx/wp-content/transparencia/XVIII/2015-2018/2016/ACTA%20No%20034%20ORD%2813-SEPT-16%29.pdf) | 34 | 24 | 79 | 0 |
| Grande | [ACTA_No_036_EXT_09-SEP-19](https://apaseoelgrande.gob.mx/wp-content/transparencia/XVIII/2018-2021/2019/ACTA_No_036_EXT%2809-SEP-19%29.pdf) | 24 | 17 | 88 | 0 |
| Grande | [ACTA_No_041_EXT_16-DIC-16](https://apaseoelgrande.gob.mx/wp-content/transparencia/XVIII/2015-2018/2016/ACTA%20No%20041%20EXT%2816-DIC-16%29.pdf) | 24 | 33 | 96 | 1 |
| Grande | [ACTA_No_043_EXT_28-OCT-19](https://apaseoelgrande.gob.mx/wp-content/transparencia/XVIII/2018-2021/2019/ACTA_No_043_EXT%2828-OCT-19%29.pdf) | 22 | 23 | 68 | 0 |
| Grande | [ACTA_No_048_ORD_12-DIC-19](https://apaseoelgrande.gob.mx/wp-content/transparencia/XVIII/2018-2021/2019/ACTA_No_048_ORD%2812-DIC-19%29.pdf) | 28 | 25 | 75 | 0 |
| Grande | [ACTA_No_050_EXT_26-DIC-19](https://apaseoelgrande.gob.mx/wp-content/transparencia/XVIII/2018-2021/2019/ACTA_No_050_EXT%2826-DIC-19%29.pdf) | 38 | 47 | 82 | 0 |
| Grande | [ACTA_No_066_ORD_15-NOV-17](https://apaseoelgrande.gob.mx/wp-content/transparencia/XVIII/2015-2018/2017/ACTA_No_066_ORD%2815-NOV-17%29.pdf) | 7 rec. | 0 | 71 | 1 |
| Grande | [ACTA_No_071_ORD_20-DIC-17](https://apaseoelgrande.gob.mx/wp-content/transparencia/XVIII/2015-2018/2017/ACTA_No_071_ORD%2820-DIC-17%29.pdf) | 20 rec. | 0 | 70 | 1 |
| Alto | [15-18_55_LV_VIGESIMA_SEGUNDA_SESI_N_EXTRAORDINARIA_23_DIC](https://drive.google.com/file/d/1UL3SdZ_-fsD30DGnVwEMmaKPCIuSbl5M/view) | 7 | 0 | 71 | 1 |
| Alto | [15-18_57_LVII_VIGESIMA_CUARTA_11_DE_ENERO](https://drive.google.com/file/d/1bQOufiTUa57wTxLtnAMEw0XtMRBT_fZj/view) | 26 | 4 | 46 | 0 |
| Alto | [15-18_60_LX_7_DE_FEBERO_PARTE_1](https://drive.google.com/file/d/1BzTNsWx6FoaxZtY9nWUhiIX5FbmW2bXv/view) | 71 | 0 | 99 | 1 |
| Alto | [15-18_60_LX_7_DE_FEBERO_PARTE_2](https://drive.google.com/file/d/1N11jvvl6dFivfduaKn6AVFVp9CP64Jps/view) | 71 | 0 | 99 | 0 |
| Alto | [15-18_60_LX_7_DE_FEBERO_PARTE_3](https://drive.google.com/file/d/1dzo1yt36_6LKduM2OSAgXC8ZtaM8jNmC/view) | 64 | 0 | 100 | 0 |
| Alto | [15-18_92_XCII_22_DE_DICIEMBRE_DE_2017](https://drive.google.com/file/d/12BenGFE-nuRtFwwCwfmVIGQSQa_6pkxw/view) | 24 | 0 | 100 | 0 |
| Alto | [15-18_93_XCIII_22_DE_DICIEMBRE_DE_2017_PARTE_1](https://drive.google.com/file/d/1kepgi5VBH-tALwjXLuJxHQpUmzgbpqPh/view) | 94 | 1 | 68 | 1 |
| Alto | [15-18_104_CIV_23_DE_MARZO_DE_2018](https://drive.google.com/file/d/1jeBAsJ1IRcpKaL93fdD-s07vy4KAa2xe/view) | 15 | 0 | 93 | 1 |
| Alto | [15-18_105_CV_23_DE_MARZO_DE_2018](https://drive.google.com/file/d/1lsDmFkXRorDbAzUTc8C1OqRJocpe49mH/view) | 42 | 0 | 76 | 1 |
| Alto | [15-18_107_CVII_16_DE_ABRIL_DE_2018](https://drive.google.com/file/d/1PqssGm9iZ6gJ9aLSlLIFcpEBlZdw18Zp/view) | 6 | 0 | 83 | 0 |
| Alto | [15-18_112_CXII_16_DE_MAYO_DE_2018](https://drive.google.com/file/d/1l_qU4hF7gU1GMo1iGKkCvvdx6it2RYQA/view) | 4 | 0 | 100 | 0 |
| Alto | [15-18_116_CXVI_27_DE_JUNIO_DE_2018](https://drive.google.com/file/d/1yUv00yt621WnRcS11xAc-yR2hAup3vHk/view) | 18 | 0 | 94 | 0 |
| Alto | [15-18_96_XCVI_29_DE_ENERO_DE_2018](https://drive.google.com/file/d/1kUqk5Gx32mFl-lzobP-Kcm9T_W_Q1XHO/view) | 14 | 0 | 93 | 1 |
| Alto | [15-18_INSTALACION_2015_2018](https://drive.google.com/file/d/1KFqDGpLQNsRR93KfWE45LcIlJpFAKeQt/view) | 7 | 0 | 100 | 0 |
| Alto | [18-21_10_X_29_DE_NOVIEMBRE_DE_2018](https://drive.google.com/file/d/1jZvtRzueGO6pWEnZXlFdEtnlVjbNqKta/view) | 3 | 0 | 67 | 1 |
| Alto | [18-21_11_XI_5_DE_DICIEMBRE_DE_2018_B](https://drive.google.com/file/d/1A6yjzt5LnnBomJIWCwxKho36W-A1-n9Q/view) | 20 | 0 | 95 | 1 |
| Alto | [18-21_12_XII_17_DE_DICIEMBRE_DE_2018](https://drive.google.com/file/d/1uMwg2PuZ4GNVbOmglXryx6zO1oevrVqE/view) | 4 | 25 | 75 | 1 |
| Alto | [18-21_13_XIII_20_DE_DICIEMBRE_DE_2018_II_PRIVADA](https://drive.google.com/file/d/1ojNybR9ivs1gCungT8J6JXCEYXhcZlYS/view) | 3 | 0 | 100 | 0 |
| Alto | [18-21_14_XIV_20_DE_DICIEMBRE_DE_2018_B](https://drive.google.com/file/d/1Ot8oBiNBciBykq4hKF4BVa7Eb09cev5G/view) | 30 | 0 | 90 | 1 |
| Alto | [18-21_15_XV_21_DE_DICIEMBRE_DE_2018](https://drive.google.com/file/d/1IyvMrJdWPEOjUzWmZhb8e22y-FR2p_aj/view) | 3 | 0 | 67 | 1 |
| Alto | [18-21_16_XVI_31_DE_DICIEMBRE_DE_2018](https://drive.google.com/file/d/1PBWuKkWMsT2SA1PtfkMNAx4Wtg2YcAgx/view) | 3 | 0 | 67 | 1 |
| Alto | [18-21_17_XVII_31_DE_DICIEMBRE_DE_2018_PARTE_1](https://drive.google.com/file/d/1BGT874Hid9bRDo1xjKoSHiYAt_DrA8cY/view) | 52 | 12 | 83 | 0 |
| Alto | [18-21_17_XVII_31_DE_DICIEMBRE_DE_2018_PARTE_2](https://drive.google.com/file/d/1GV6oa9QHWqmvFmBWU-95KvLq9KxKrR_7/view) | 55 | 0 | 75 | 4 |
| Alto | [18-21_1_I_10_DE_OCTUBRE_DE_2018](https://drive.google.com/file/d/10UNbvBpVrIn9MrqQWVVlTJj5HPyob-z1/view) | 14 | 0 | 79 | 1 |
| Alto | [18-21_2_II_17_DE_OCTUBRE_DE_2018](https://drive.google.com/file/d/1zNZv38UpsqTf627b7nP9kxFWQvoIGjY4/view) | 5 | 0 | 80 | 1 |
| Alto | [18-21_3_III_24_DE_OCTUBRE_DE_2018](https://drive.google.com/file/d/1BU_g1omA4bDKlkGdlLTQkWSZZS3IP8x8/view) | 6 | 0 | 100 | 0 |
| Alto | [18-21_44_XLIV_8_DE_AGOSTO_DE_2018](https://drive.google.com/file/d/1g6HthI1O0RDH7IsynXuoQcVRnJoHh2fc/view) | 6 | 0 | 100 | 0 |
| Alto | [18-21_4_IV_19_DE_OCTUBRE_DE_2018](https://drive.google.com/file/d/1c1jCyaRAslDlOUBu8xWmJZZdEMc3q-AL/view) | 37 | 0 | 38 | 8 |
| Alto | [18-21_5_V_PRIMERA_PRIVADA_7_DE_NOVIEMBRE_DE_2018](https://drive.google.com/file/d/1YJWkYL6gA1DUV8klRapFqWJafqkyAend/view) | 4 | 0 | 75 | 1 |
| Alto | [18-21_6_VI_8_DE_NOVIEMBRE_DE_2018](https://drive.google.com/file/d/1ZJCaPlWskML2wilg10hE811cBauXHlHN/view) | 4 | 0 | 100 | 0 |
| Alto | [18-21_7_VII_9_DE_NOVIEMBRE_DE_2018](https://drive.google.com/file/d/1vdDYpLbnvFxpRYV-vF4BBxNJDdtFFwPE/view) | 8 | 0 | 100 | 0 |
| Alto | [18-21_8_VIII_10_DE_NOVIEMBRE_DE_2018](https://drive.google.com/file/d/1oEUFeGZkHN-Nv3erxNUd-W5-gsBYMQj1/view) | 85 | 2 | 72 | 1 |
| Alto | [18-21_9_IX_29_DE_NOVIEMBRE_DE_2018](https://drive.google.com/file/d/1GxRZUGVuK3RJBIp-_Hsw2rN-QNhL1HOU/view) | 30 | 0 | 53 | 1 |
| Alto | [15-18_16_XVI_5_DE_ENERO_DEL_2016](https://drive.google.com/file/d/1Q762d8U52afjpWokplotTohHLjjNYSpN/view) | 13 | 0 | 100 | 0 |
| Alto | [15-18_17_XVII_20_DE_ENERO_2016](https://drive.google.com/file/d/1NAy53E0NGFmpVM1gxazdknLpYCTO3UEU/view) | 15 | 0 | 100 | 0 |
| Alto | [15-18_18_XVIII_26_DE_ENERO_DE_2016](https://drive.google.com/file/d/1x6b2IFfruqTErkU3hV8fjZoo0V4e2h4G/view) | 20 | 0 | 95 | 0 |
| Alto | [15-18_19_XIX30_DE_ENERO_DE_2016](https://drive.google.com/file/d/1Xu8_ZM2aTsCshwv3xRXyjyStWUtc5oD6/view) | 37 | 0 | 57 | 1 |
| Alto | [15-18_20_XX_9_DE_FEBRERO_DE_2016](https://drive.google.com/file/d/136VLAm9hTsGD-AgpFbhs2mou6a-x-OfV/view) | 104 | 3 | 72 | 15 |
| Alto | [15-18_21_XXI_15_DE_FEBRERO_DE_2016](https://drive.google.com/file/d/1I_hqNVmNEfPcDHIgf0PSIAgz6YUcp3aY/view) | 52 | 0 | 31 | 13 |
| Alto | [15-18_22_XXII_22_DE_FEBRERO_2016_PARTE_1](https://drive.google.com/file/d/1EHxfYZ5EPSkxDuGNCMsDMEoZxVNuawJ1/view) | 61 | 0 | 100 | 1 |
| Alto | [15-18_22_XXII_22_DE_FEBRERO_DE_2016](https://drive.google.com/file/d/1yXeM-xZq1JWdJD8AYw_xJZvisAk8f2fy/view) | 90 | 0 | 81 | 7 |
| Alto | [15-18_23_XXIII25_DE_FEBRERO_2016](https://drive.google.com/file/d/1v48WV3SpBwx7tdEuaghw9xAZLyQt4SUk/view) | 75 | 20 | 87 | 2 |
| Alto | [15-18_24_XXIV_10_DE_MARZO_2016_PARTE_2016](https://drive.google.com/file/d/1EUPrXFqfBJ8FyGd5CS6ddPrFkKVHZRhq/view) | 71 | 0 | 69 | 1 |
| Alto | [15-18_24_XXIV_10_DE_MARZO_DE_2016_PARTE_1](https://drive.google.com/file/d/14hxX1ln07btladJ-wfbD96I9A2wrwiVE/view) | 74 | 1 | 99 | 1 |
| Alto | [15-18_25_XXV_28_DE_MARZO_DE_2016](https://drive.google.com/file/d/1W-H4fqB9pphRPY32E1sYM06uPRre1YGI/view) | 40 | 2 | 85 | 1 |
| Alto | [15-18_26_XXVI_7_DE_ABRIL_DE_2016](https://drive.google.com/file/d/1sfs3gMJWTqFrIX7Y5ZOvngxKPalTa81W/view) | 86 | 1 | 80 | 6 |
| Alto | [15-18_27_XXVII_18_DE_ABRIL_2016](https://drive.google.com/file/d/1eOglcRzw3t7YeH3TcY1I0yFh8eOlHD3R/view) | 11 | 36 | 91 | 0 |
| Alto | [15-18_28_XXVIII_29_DE_ABRIL_DE_2016](https://drive.google.com/file/d/1iI1AQHA5FBx-LXy1F93dSjEDN5YKG6B7/view) | 27 | 4 | 33 | 4 |
| Alto | [15-18_29_XXIX_28_DE_ABRIL_DE_2016](https://drive.google.com/file/d/115AM4nKUe9zLVIXS5ZfPOhoGV-UyJ3Zl/view) | 37 | 0 | 86 | 0 |
| Alto | [15-18_30_XXX_16_DE_MAYO_DE_2016](https://drive.google.com/file/d/1OBiCR-rZWU8I99m2Dhs-JddxxTQpPRp9/view) | 50 | 0 | 94 | 1 |
| Alto | [15-18_31_XXXI_19_DE_MAYO_DE_2016_PARTE_1](https://drive.google.com/file/d/1FaoJb4rLYMc2MCUBpSSH3aXk87TfPR5P/view) | 59 | 0 | 97 | 2 |
| Alto | [15-18_31_XXXI_19_DE_MAYO_DE_2016_PARTE_2](https://drive.google.com/file/d/1pysUFYHSe_FxSbpUVivraC1TSSZyDL3R/view) | 66 | 0 | 100 | 0 |
| Alto | [15-18_32_XXXII_26_DE_MAYO_2016](https://drive.google.com/file/d/1vWwDIM2boja9gKKgzJBDL87ZoteSYxuT/view) | 7 | 0 | 100 | 0 |
| Alto | [15-18_33_XXXIII_31_DE_MAYO_DE_2016](https://drive.google.com/file/d/1_9o7FpeiGR_nXJRfl1LbLCW3ZQMhIe-n/view) | 59 | 0 | 76 | 5 |
| Alto | [15-18_34_XXXIV_15_DE_JUNIO_DE_2016_PARTE_1](https://drive.google.com/file/d/1m2vSVlYVT7e6BYabD0SBfkk5xES7W4ke/view) | 16 | 0 | 94 | 1 |
| Alto | [15-18_34_XXXIV_15_DE_JUNIO_DE_2016_PARTE_2](https://drive.google.com/file/d/1Oq1PczkdEaS6mj8DL1WSNGIdElnpP34k/view) | 22 | 5 | 55 | 8 |
| Alto | [15-18_34_XXXIV_15_DE_JUNIO_DE_2016_PARTE_3](https://drive.google.com/file/d/1LkxnSHj79mpqNJt64T-dEwZ8pHmZBScx/view) | 13 | 0 | 92 | 0 |
| Alto | [15-18_35_XXXV_21_DE_JUNIO_DE_2016](https://drive.google.com/file/d/1iBhOLLZuWvAgMivoFWRJdtD8Qmi-A_yk/view) | 35 | 6 | 66 | 0 |
| Alto | [15-18_36_XXXVI_29_DE_JUNIO_DE_2016](https://drive.google.com/file/d/1G1BmLrjUY2Cw8C6LQYo6gZ9Qb07xkhxW/view) | 46 | 0 | 50 | 2 |
| Alto | [15-18_37_XXXVII_14_JULIO_DE_2016_PARTE_1](https://drive.google.com/file/d/1vhJXBwsMwGkE0rti7pDbEIoeYnr3iCaY/view) | 13 | 0 | 92 | 1 |
| Alto | [15-18_37_XXXVII_14_JULIO_DE_2016_PARTE_2](https://drive.google.com/file/d/1r5Y78Cv6UFvagxTKYTFMWG8jh3qSWx5F/view) | 60 | 2 | 68 | 5 |
| Alto | [15-18_37_XXXVII_14_JULIO_DE_2016_PARTE_3](https://drive.google.com/file/d/1ssZ2Phw5RvSh41gXm-_n7E5gEXISAt6e/view) | 13 | 0 | 46 | 1 |
| Alto | [15-18_38_XXXVIII_28_DE_JULIO_DE_2016](https://drive.google.com/file/d/1dx_i0XKCLrlQH2B_TKfPtIWXkuxudsQC/view) | 69 | 6 | 48 | 4 |
| Alto | [15-18_39_XXXIX_1_DE_AGOSTO_DE_2016](https://drive.google.com/file/d/1m7jWUlq__rRfn2ubukEzcaqEDJKY-QNJ/view) | 6 | 0 | 100 | 0 |
| Alto | [15-18_40_XL18_DE_AGOSTO_DE_2016](https://drive.google.com/file/d/1RgMLHcHqSptriT3KkoAinevZh9YpHMIG/view) | 72 | 0 | 89 | 4 |
| Alto | [15-18_41_XLI_30_DE_AGOSTO_DE_2016_PARTE_2](https://drive.google.com/file/d/1jIK-dYrPYIt9xXpXgVBhSGuNCliCk72B/view) | 168 | 0 | 54 | 2 |
| Alto | [15-18_41_XLI_30_DE_AGOSTO_DE_2016_PARTE_3](https://drive.google.com/file/d/1t8uh_5lBZpZSXInkSII3jh4bTeyLgCOD/view) | 96 | 0 | 77 | 1 |
| Alto | [15-18_41_XLI_3O_DE_AGOSTO_DE_2016_PARTE_1](https://drive.google.com/file/d/1brpjmG6UxMeHkkFj2lFr-OZvKcA_nI_f/view) | 35 | 0 | 66 | 0 |
| Alto | [15-18_42_XLII_30_DE_AGOSTO_DE_2016](https://drive.google.com/file/d/1sBAaSBTeDTbypWGes18xFAp3QEQdi0xh/view) | 56 | 4 | 80 | 8 |
| Alto | [15-18_43_XLIII_PRIMER_INFORME_DE_GOBIERNO_7_DE_SEP_2016](https://drive.google.com/file/d/1O6OatsuEHonUrEtK1leJpJLtYouMjjU_/view) | 18 | 0 | 17 | 0 |
| Alto | [15-18_44_XLIV_23_DE_SEPTIEMBRE_DE_2016](https://drive.google.com/file/d/15bhndaLOu5Tb-_G7N-GDP7tR2IH0tKGr/view) | 23 | 0 | 52 | 0 |
| Alto | [15-18_45_XLV_29_DE_AGOSTO_DE_2016](https://drive.google.com/file/d/1yMjQHUh9xiIsNkymrxvkHNLJQd2v0oLM/view) | 14 | 0 | 50 | 0 |
| Alto | [15-18_46_XLVI_21_DE_OCTUBRE_2016](https://drive.google.com/file/d/1cLRkGb87mkEMMKKL03KxiUqkK1NaHJ0q/view) | 15 | 0 | 33 | 0 |
| Alto | [15-18_47_XLVII_26_OCTUBRE_2016_PARTE_1](https://drive.google.com/file/d/19vBWK4Olfv_prCS-wlrSP83R3A-kMiUZ/view) | 64 | 0 | 36 | 3 |
| Alto | [15-18_47_XLVII_26_OCTUBRE_2016_PARTE_2](https://drive.google.com/file/d/1u-4cDDmG9v1n68Nd5RFhwCilBMv1aPlH/view) | 46 | 2 | 78 | 0 |
| Alto | [15-18_47_XLVII_26_OCTUBRE_2016_PARTE_3](https://drive.google.com/file/d/1MMdVppPi9SF4bAr44hrQkEQ0H70Jsxwf/view) | 30 | 0 | 60 | 0 |
| Alto | [15-18_47_XLVII_26_OCTUBRE_2016_PARTE_4](https://drive.google.com/file/d/1oMA7V5hcJYA_CRbIQMQuPd7WzXc5sZX4/view) | 4 | 0 | 25 | 1 |
| Alto | [15-18_48_XLVlll_03_DE_NOVIEMBRE_2016](https://drive.google.com/file/d/1_q_y7XjhO5IErn-WQALRApd1aa2KJLgE/view) | 23 | 0 | 35 | 1 |
| Alto | [15-18_49_XLIV_VIG_SIMA_EXTRAORDINAIRA_24_NOVIEMBRE_DE_2016](https://drive.google.com/file/d/1ID1M-4jIMgMFs7aqmpcWIFYKD69mbmrS/view) | 26 | 0 | 42 | 1 |
| Alto | [15-18_50_L_30_DE_NOVIEMBRE_2016PARTE_2](https://drive.google.com/file/d/1dT29fHggj8KkZvYXvAC2vwy3pT054wNq/view) | 77 | 1 | 31 | 50 |
| Alto | [15-18_50_L_30_DE_NOVIEMBRE_DE_2016](https://drive.google.com/file/d/12JMXS1ZVjAhvKHvRLekGyJND5zGd7frv/view) | 62 | 8 | 56 | 16 |
| Alto | [15-18_51_LI_5_DE_DICIEMBRE_DE_2016](https://drive.google.com/file/d/1-qerA8PmSUcWd8YZszFGt4XvIdeVUdnO/view) | 7 | 0 | 86 | 0 |
| Alto | [15-18_52_LII_TRIG_SIMA_8_DICIEMBRE_DE_2016](https://drive.google.com/file/d/1T7z2olXFhJF89J_nbAEANbwBzgeJxDH9/view) | 13 | 0 | 38 | 0 |
| Alto | [15-18_53_LIII_19_DE_DICIEMBRE_DE_2016](https://drive.google.com/file/d/1i0TN0EmNqBsDyGSs4F4sSoB6-kqS2yuW/view) | 68 | 0 | 76 | 1 |
| Alto | [15-18_54_LIV_20_DE_DICIEMBRE_DE_2016](https://drive.google.com/file/d/1oBVO-EgAbStPXVxZRkkn5ymgIsY2yFF5/view) | 85 | 1 | 64 | 2 |
| Alto | [15-18_56_LVI_30_DE_DICIEMBRE_DE_2016](https://drive.google.com/file/d/1tEgI2uTuxevlpAByQBlKeL_lEwS65UR2/view) | 39 | 0 | 38 | 9 |
| Alto | [18-21_18_XVIII_4_DE_ENERO_DE_2019](https://drive.google.com/file/d/1utp6yipB44aUmfCDkzw9b6T8AXjhsklt/view) | 3 | 0 | 100 | 0 |
| Alto | [18-21_19_XIX_17_DE_ENERO_DE_2019](https://drive.google.com/file/d/15cI_fP0IuroggRwsGFdyR16NtiRv8TJ1/view) | 53 | 0 | 96 | 1 |
| Alto | [18-21_20_XX_18_DE_ENERO_DE_2019](https://drive.google.com/file/d/1Y7LgAaW7ISyJBYaDS0v3MD_DtSVzVY8A/view) | 17 | 0 | 65 | 1 |
| Alto | [18-21_21_XXI_24_DE_ENERO_DE_2019](https://drive.google.com/file/d/1hGSrvgAA2VclL9Qbty93PFKTw9tM4Q0j/view) | 5 | 0 | 100 | 0 |
| Alto | [18-21_22_XXII_24_DE_ENERO_DE_2019](https://drive.google.com/file/d/1cDttlBMMjx4hGue0UlRJV9iCLZcVN-lr/view) | 10 | 0 | 30 | 2 |
| Alto | [18-21_23_XXIII_31_DE_ENERO_DE_2019](https://drive.google.com/file/d/1w_M1hUMD0U6cHHh4Q5hTqxjKmskJRFq7/view) | 42 | 0 | 40 | 11 |
| Alto | [18-21_24_XXIV_5_DE_FEBRERO_DE_2019](https://drive.google.com/file/d/1zf_ex7eDpvLym3lUlRDr1WshFmI16p8Q/view) | 19 | 0 | 95 | 1 |
| Alto | [18-21_25_XXV_25_DE_FEBRERO_DE_2019](https://drive.google.com/file/d/15tPlPqh_18Bo7uniIof82Z5qXuub3wRU/view) | 120 | 3 | 62 | 15 |
| Alto | [18-21_26_XXVI_5_DE_MARZO_2019](https://drive.google.com/file/d/1VlNiNgfIDy3Huso4MnyvC7Ty7aHFox2H/view) | 3 | 0 | 67 | 1 |
| Alto | [18-21_27_XXVII_20_DE_MARZO_DE_2019](https://drive.google.com/file/d/1RTP_Pr-dKgBHzuUjHnqm-SiSiTUWVvNb/view) | 23 | 0 | 91 | 0 |
| Alto | [18-21_28_XXVIII_28_DE_MARZO_2019](https://drive.google.com/file/d/1_ull3eD89jyCkvEPibNdDxqCwL2zVcxF/view) | 3 | 0 | 100 | 0 |
| Alto | [18-21_29_XXIX_31_DE_MARZO_DE_2019](https://drive.google.com/file/d/1Smq62YioCnXMgb2ZY7YCFzNpSgooQIDo/view) | 36 | 0 | 47 | 2 |
| Alto | [18-21_30_XXX_12_DE_ABRIL_DE_2019](https://drive.google.com/file/d/1GiaWwomhjUx6rX8EhzKjRED7acL4CLwt/view) | 1 | 0 | 100 | 0 |
| Alto | [18-21_31_XXXI_25_DE_ABRIL_DE_2019](https://drive.google.com/file/d/12brPXmxMUnLlsTPzrSu91w_XE3fgVC8G/view) | 24 | 0 | 83 | 1 |
| Alto | [18-21_32_XXXII_25_DE_ABRIL_2019](https://drive.google.com/file/d/16oL5tm6KPbTUW-sy5GjW0n2X0B2vs2nj/view) | 3 | 0 | 67 | 1 |
| Alto | [18-21_33_XXXIII_30_de_abril_de_2019](https://drive.google.com/file/d/1urlRM7WYQFyMdWAkV_QnHUXP7H7a-xZf/view) | 9 | 0 | 44 | 0 |
| Alto | [18-21_34_XXXIV_10_DE_MAYO_DE_2019](https://drive.google.com/file/d/1-RVOhBDGHB74QxQpdanp1lA0vjG8UG6q/view) | 24 | 0 | 50 | 0 |
| Alto | [18-21_35_XXXV_14_DE_MAYO_DE_2019](https://drive.google.com/file/d/1O1qFYpysdug971Jt6OjcKOfgAN03yhA5/view) | 22 | 0 | 27 | 5 |
| Alto | [18-21_36_XXXVI_17_DE_MAYO_2019_PARTE_1](https://drive.google.com/file/d/1RvdVkYiyyLG8QKDDsFmxTWsYkMZYOd-J/view) | 97 | 0 | 46 | 1 |
| Alto | [18-21_36_XXXVI_17_DE_MAYO_2019_PARTE_2](https://drive.google.com/file/d/1zMhsXJRpFhnPQl5Jc5nrNEQxklksWima/view) | 106 | 0 | 100 | 0 |
| Alto | [18-21_37_XXXVII_27_MAYO_DE_2019](https://drive.google.com/file/d/1ov6dooLjG3cRvJcPKDZzbR-Zg_6CF3TJ/view) | 19 | 0 | 95 | 1 |
| Alto | [18-21_38_XXXVIII_12_DE_JUNIO_DE_2019](https://drive.google.com/file/d/1HERI8lUmTT-z79yQWs644FfkO4G6qq5A/view) | 3 | 0 | 100 | 0 |
| Alto | [18-21_39_XXXIX_19_DE_JUNIO_DE_2019](https://drive.google.com/file/d/1NfTlcT4TlFfONOez91dEfeOzqtuuxCev/view) | 20 | 0 | 90 | 1 |
| Alto | [18-21_40_XL_29_DE_JUNIO_DE_2019_PARTE_1](https://drive.google.com/file/d/1N23aP6ivZ9WDlYJSshq10jBYINWPkO-A/view) | 6 | 0 | 83 | 0 |
| Alto | [18-21_40_XL_29_DE_JUNIO_DE_2019_PARTE_3](https://drive.google.com/file/d/17qAe7wAr_6p2QoqzBa1CApmKtamn6CkX/view) | 98 | 1 | 49 | 1 |
| Alto | [18-21_42_XLII_29_DE_JULIO_DE_2019](https://drive.google.com/file/d/1hbuJKs6LYRJLRXWbD1_GdjWbkG17g4GR/view) | 95 | 0 | 82 | 11 |
| Alto | [18-21_43_XLIII_31_DE_JULIO_DE_2019](https://drive.google.com/file/d/1t-DGQA9bRFWy8nFKcvGh7rG6J6cG7sx8/view) | 79 | 0 | 72 | 15 |
| Alto | [18-21_45_XLV_30_DE_AGOSTO_DE_2019_P-1](https://drive.google.com/file/d/1iS3qLwP1xu7U57z3JuySd3arCdWwpFQQ/view) | 59 | 0 | 44 | 1 |
| Alto | [18-21_45_XLV_30_DE_AGOSTO_DE_2019_P-2](https://drive.google.com/file/d/1vcfbk402ZWpeQCWD4jbCktZmcus_f4Pp/view) | 84 | 0 | 100 | 0 |
| Alto | [18-21_46_XLVI_5_DE_SEPTIEMBRE_DE_2019](https://drive.google.com/file/d/1R0Wev76qSq3NUdExXbRM67NhUe9KuW08/view) | 6 | 0 | 50 | 1 |
| Alto | [18-21_47_XLVII_10_DE_SEPTIEMBRE_DE_2019](https://drive.google.com/file/d/1q3SxLg2uztS6jnL2DAGmyN0jHOTnuqzW/view) | 36 | 0 | 39 | 8 |
| Alto | [18-21_48_XLVIII_30_DE_AGOSTO_DE_2019_P-1](https://drive.google.com/file/d/19GTFErF1LEATCK3BroXIrOFgwT5oDPnI/view) | 37 | 0 | 89 | 5 |
| Alto | [18-21_48_XLVIII_30_DE_AGOSTO_DE_2019_P-2](https://drive.google.com/file/d/1T4ncY0gJZ4pzaRk0-AJoly_SfwkgS66K/view) | 84 | 1 | 93 | 5 |
| Alto | [18-21_49_XLIX_25_DE_SEPTIEMBRE_DE_2019](https://drive.google.com/file/d/1j6vrGO4F9ma2LL_N-SUconnlCMl6KEUe/view) | 3 | 0 | 67 | 1 |
| Alto | [18-21_50_L_27_DE_SEPTIEMBRE_DE_2019](https://drive.google.com/file/d/1QN8TAVJcQ-ByuvsbUxu_3ZgFPLsu48jl/view) | 3 | 0 | 67 | 1 |
| Alto | [18-21_52_LII_30_DE_SEPTIEMBRE_DE_2019_PARTE_1](https://drive.google.com/file/d/1fnFW-QVv1Sxz1fMwWD6m_7i7UaoLQPUP/view) | 73 | 0 | 40 | 6 |
| Alto | [18-21_52_LII_30_DE_SEPTIEMBRE_DE_2019_PARTE_2](https://drive.google.com/file/d/1Fjr6x4dJ83SJ-agY5utnc9AF0DjQpxQx/view) | 60 | 0 | 77 | 1 |
| Alto | [18-21_53_LIII_28_DE_OCTUBRE_DE_2019](https://drive.google.com/file/d/1-pL7PjmoHO75-iw1_uW0qtnLxNG8mRmr/view) | 10 | 0 | 80 | 0 |
| Alto | [18-21_54_LIV_31_DE_OCTUBRE_DE_2019](https://drive.google.com/file/d/1W5vHo0VR8Ni2t46UNxHUcWtQ7oZLL_Y6/view) | 9 | 0 | 89 | 1 |
| Alto | [18-21_55_LV_5_DE_DICIEMBRE_DE_2019_PARTE_1](https://drive.google.com/file/d/1nQY7Epgkd3vwqk4K02o9nDiHsglcRlhM/view) | 3 | 0 | 67 | 1 |
| Alto | [18-21_55_LV_5_DE_DICIEMBRE_DE_2019_PARTE_2](https://drive.google.com/file/d/1f0qH13eiGf0O0UPu-Naff3tRbEYYzq83/view) | 90 | 0 | 41 | 1 |
| Alto | [18-21_56_LVI_13_de_noviembre_de_2019](https://drive.google.com/file/d/1EYM4njOVzV6Iv-kmw3-jkUp04FzY32Rt/view) | 4 | 0 | 100 | 0 |
| Alto | [18-21_57_LVII_25_DE_NOVIEMBRE_DE_2019](https://drive.google.com/file/d/1ohJZr-m82QYYuY6v6N5wJ2tCh91iiOw_/view) | 3 | 0 | 100 | 1 |
| Alto | [18-21_58_LVIII_28_DE_NOVIEMBRE_DE_2019](https://drive.google.com/file/d/1JoxP4VJUQP7ykWJGPgcPGWu2BpPRMlGA/view) | 39 | 0 | 82 | 0 |
| Alto | [18-21_59_LIX_5_DE_DICIEMBRE_DE_2019](https://drive.google.com/file/d/1Hkt7uSjDyE3ONPsgid0He3H8SBB-jrww/view) | 62 | 0 | 35 | 6 |
| Alto | [18-21_60_LX_5_DE_DICIEMBRE_DE_2019](https://drive.google.com/file/d/1RhJLsohA2NgwM2Q4BbZB-MgnGUNfz5pa/view) | 93 | 0 | 56 | 1 |
| Alto | [18-21_61_LXI_17_DE_DICIEMBRE_2019_PARTE_1](https://drive.google.com/file/d/1HpfK4N1L78irxmYfdxayjZV4YSsdoH_k/view) | 50 | 0 | 36 | 7 |
| Alto | [18-21_61_LXI_17_DE_DICIEMBRE_2019_PARTE_2](https://drive.google.com/file/d/1HoSdx6T6MAyv0DbPB7i0VE45LMnG1OKP/view) | 86 | 0 | 71 | 1 |
| Alto | [18-21_61_LXI_17_DE_DICIEMBRE_2019_PARTE_3](https://drive.google.com/file/d/1QCl1eER184eFmYxXIJLZS4q0L8TbCM-H/view) | 98 | 0 | 66 | 5 |
| Alto | [18-21_62_LXII_17_DE_DICIEMBRE_DE_2019](https://drive.google.com/file/d/1k3p5NgAKyRrkrIc0dUG3yQKEYB8K2wCQ/view) | 5 | 0 | 80 | 1 |
| Alto | [18-21_101CI_PARTE_2](https://drive.google.com/file/d/1VIzfT8nmhldcJYKI1nkMeZHGrdCRipHr/view) | 79 | 3 | 48 | 23 |
| Alto | [18-21_101_CI_PARTE_1](https://drive.google.com/file/d/15JZIRptSTHWumF7qhb93NMvRdkxHI7VM/view) | 76 | 4 | 59 | 13 |
| Alto | [18-21_101_CI_PARTE_3](https://drive.google.com/file/d/1ob9BHsSe4BQKWNtkBM-jyk5whXLaj7d6/view) | 44 | 0 | 45 | 17 |
| Alto | [18-21_102_CII_PARTE_1](https://drive.google.com/file/d/1BgXS7WX82QgsrbNo8IRLUFbRKP2hMUCB/view) | 46 | 0 | 98 | 0 |
| Alto | [18-21_114_CXIV_30_DE_JULIO_202_PART_1](https://drive.google.com/file/d/1Bmwnbqftb1-dnVqiFUrMH61SyF4X9G4U/view) | 38 | 8 | 63 | 0 |
| Alto | [18-21_114_CXIV_30_DE_JULIO_202_PART_2](https://drive.google.com/file/d/1tcj1kk81fh82OoYCcEidL0yhFL0Cp_ZO/view) | 116 | 1 | 61 | 4 |
| Alto | [18-21_25_XXV_ANEXOS_DEL_ACTA_PROGRAMA_DE_GOBIERNO_III](https://drive.google.com/file/d/1svycEg8gecRWUhaN_wsSPkfhpVM2fNJv/view) | 25 | 0 | 76 | 1 |
| Alto | [18-21_41_XLI_TERCERA_SESI_N_PRIVADA](https://drive.google.com/file/d/1_OEPukH2ELFzuMOtaclH_aJIsCj7szwr/view) | 4 | 0 | 75 | 1 |
| Alto | [18-21_51_LI_30_DE_SEPTIEMBRE_DE_19_PRIMER_INFORME](https://drive.google.com/file/d/1LGrq9rrXaWxH595KDcTckgUu2vWxbqE6/view) | 10 | 0 | 40 | 1 |
| Alto | [18-21_96_XCVI_30_DIC_20_P-1](https://drive.google.com/file/d/1Tuw4Xp86XJnO58dn_4qj34o2YbZtvLuC/view) | 41 | 34 | 41 | 1 |
| Alto | [18-21_96_XCVI_30_DIC_20_P-2](https://drive.google.com/file/d/1nmJxlKGN18mO7GWhsqD0ts5t4SEaylGb/view) | 95 | 24 | 63 | 19 |
| Alto | [18-21_103_CIII_3_DE_ABRIL_21](https://drive.google.com/file/d/1LAQprOi7DqoUS3rPvU6hp9S37I-2nIYx/view) | 6 | 0 | 100 | 0 |
| Alto | [18-21_113_CXIII_28_DE_JULIO_21](https://drive.google.com/file/d/1I3GFBdrA7AmmkX6ZBp6JAfXaczg_-DLd/view) | 29 | 48 | 52 | 0 |
| Alto | [18-21_125_CXXV_25_SEP_21000](https://drive.google.com/file/d/1BgmAuxKrPnP2IU0OiU0epJtnsO-7ipwm/view) | 3 | 0 | 67 | 0 |
| Alto | [15-18_10_X_2_DE_DICIEMBRE_DE_2015](https://drive.google.com/file/d/1CP9unSSFTPO0dGULQO819q9tE5a0bRTF/view) | 10 | 0 | 80 | 1 |
| Alto | [15-18_11_XI_5_DE_DICIEMBRE_DE_2015](https://drive.google.com/file/d/1YRxLkTZvfiP3mtX47-dgYU4regQh25EJ/view) | 5 | 0 | 100 | 0 |
| Alto | [15-18_12_XII_8_DE_DICIEMBRE_DE_2015](https://drive.google.com/file/d/1TrvFXWg089sDrGWAR2mKaqSKkjNNy9PF/view) | 25 | 0 | 96 | 0 |
| Alto | [15-18_12_XII_8_DE_DICIEMBRE_DE_2015_FIRMAS_COMPLETAS](https://drive.google.com/file/d/1z53C5DpATHVb4WrG-N6s-_tbT2D_z5eE/view) | 21 | 0 | 100 | 0 |
| Alto | [15-18_13_XIII_14_DE_DICIEMBRE_DE_2015](https://drive.google.com/file/d/1et8gcb8P9KG98vF_0tqDjDjQegMD8XpK/view) | 8 | 0 | 100 | 0 |
| Alto | [15-18_14_XIV_31_DE_DICIEMBRE_DE_2015](https://drive.google.com/file/d/1G4XWYmew6gRjmIf2WsmVCBVSEfZE1rE0/view) | 74 | 0 | 73 | 22 |
| Alto | [15-18_15_XV_31_DE_DICIEMBRE_DE_2015_PARTE_1](https://drive.google.com/file/d/1vtUvCLvSHJJ1ZY7D7z7KEM34uPV0F_oY/view) | 84 | 12 | 80 | 15 |
| Alto | [15-18_15_XV_31_DE_DICIEMBRE_DE_2015_PARTE_2](https://drive.google.com/file/d/1jz0dsZNZrAFCWBJS5euAhzsRVaxxEkVV/view) | 66 | 8 | 76 | 1 |
| Alto | [15-18_15_XV_31_DE_DICIEMBRE_DE_2015_PARTE_3](https://drive.google.com/file/d/1Z_XL1bsQ4mWrugDI3Qx8Nqnj3wW10Qq-/view) | 47 | 2 | 51 | 3 |
| Alto | [15-18_1_I_10_OCTUBRE_2015](https://drive.google.com/file/d/13ph_uLgAAiJpdiLpjjUIiD4mOVYwIbTV/view) | 10 | 0 | 60 | 2 |
| Alto | [15-18_2_II_EXTRAORDINARIA_12_DE_OCTUBRE_DE_2015](https://drive.google.com/file/d/1-UBpIfzWocxEa5ZRCWXE8DWLMsF3S6XX/view) | 3 | 0 | 100 | 0 |
| Alto | [15-18_3_III_16_DE_NOVIEMBRE_DE_2015](https://drive.google.com/file/d/1ZU_YiSeioWNeaDyu9R_ugD3uU0HLp5zr/view) | 10 | 0 | 100 | 0 |
| Alto | [15-18_4_IV_30_DE_OCTUBRE_DE_2015](https://drive.google.com/file/d/1xrtsuM14AZ2mOydkxgea9A2TccxYVdGb/view) | 11 | 0 | 27 | 1 |
| Alto | [15-18_5_V_6_DE_NOVIEMBRE_DE_2015](https://drive.google.com/file/d/1xnk2B2Q47jLHk03ncV65Gp2-8istGU4K/view) | 18 | 0 | 94 | 2 |
| Alto | [15-18_6_VI_11_DE_NOVIEMBRE_DE_2015](https://drive.google.com/file/d/13BEf8oKCdhTTFEM_xUwJrIFsQSGaCTwY/view) | 8 | 0 | 50 | 1 |
| Alto | [15-18_7_VII_12_DE_NOVIEMBRE_DE_2015_PARTE_1](https://drive.google.com/file/d/1ZeerL-0WAY4Ksy4XfmbzpUK3ZUKu3CF7/view) | 45 | 0 | 51 | 2 |
| Alto | [15-18_7_VII_12_DE_NOVIEMBRE_DE_2015_PARTE_2](https://drive.google.com/file/d/1Sj6EZz8ddzdnczSV2By8NThun5Fonrjj/view) | 74 | 0 | 99 | 0 |
| Alto | [15-18_7_VII_12_DE_NOVIEMBRE_DE_2015_PARTE_3](https://drive.google.com/file/d/1tuf8ns8RaTaTKxTqEieHklzCQnZLWLTF/view) | 50 | 2 | 34 | 4 |
| Alto | [15-18_8_VIII_13_DE_NOVIEMBRE_DE_2015](https://drive.google.com/file/d/1NyjmMuGtymW_HZYAR-BoZosOPF-V_UUT/view) | 8 | 0 | 50 | 0 |
| Alto | [15-18_9_IX_27_DE_NOVIEMBRE_DE_2015](https://drive.google.com/file/d/1DbmO2VQOhNMAuOVj38sdjpOGqKxK9Q_8/view) | 11 | 0 | 45 | 0 |
