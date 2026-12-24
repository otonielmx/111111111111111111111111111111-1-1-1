# Tarea 84. Salamanca: de dónde entró el dinero del camino a El Divisador (búsqueda del 24-dic-2026)

Pregunta del usuario: localizar en los registros de ingresos del municipio de dónde entró el dinero. **Resultado: el registro que nombra al aportante no está en ninguna fuente que se pueda abrir desde aquí.** Lo que sigue es lo que sí se pudo establecer.

## Lo que consta

| Dato | Fuente | Cotejo |
|---|---|---|
| El municipio difundió el 26-oct-2023 que la empresa "ha aportado un recurso de más de un millón ochocientos mil pesos, que será gestionado por la Dirección General de Obra Pública" | [PRENSA] réplica del boletín municipal, polemicaguanajuato.com | Extracto leído por mí |
| Contrato 026-2023, 16-nov-2023, 1,814,716.28, adjudicación directa; origen "municipal" | [OFICIAL] plataforma nacional, formato 47845 | Leído por mí |
| Fondo 1723913100 "TRANSFER SEC PRIV 23": 960,466.00 (jul) → 3,666,094.67 (6-oct) → 3,853,159.67 (21-nov) → 4,094,603.17 (dic) | [OFICIAL] Periódico Oficial | Agente; 3,666,094.67 y 4,094,603.17 vistos por mí en OCR |
| De ese fondo pasaron a 2024 como "aportación de beneficiarios" 1,008,215.96: Desarrollo Rural 795,479.05 (alimento para ganado 32,638.20; pacas de rastrojo 116,484.48; "Mi familia productiva y sustentable" 233,154.00; láminas, motobombas, poliducto, tinacos y alimento 413,202.37) y Desarrollo Económico 212,736.91 ("En marcha, mi tienda al 100") | [OFICIAL] Periódico Oficial 38, 2.ª parte, 21-feb-2024, p. 157; id 16629, SHA-256 inicia `9fd0efb3daebfe36` | **Leído por mí en la imagen de la página** |

## Lo que se deduce y lo que no

- [CÁLCULO] 4,094,603.17 − 1,008,215.96 = 3,086,387.21. Esa parte del fondo privado no pasó a 2024: se gastó en 2023 o no se recaudó.
- En el anexo de lo que pasó a 2024 **no hay renglón de Obra Pública ni del camino**. La obra se ejecutó del 8-dic-2023 al 21-ene-2024.
- Los renglones identificados del fondo son aportaciones de beneficiarios de programas de apoyo (campo y tiendas). Eso encaja con el rubro de ingreso "convenio con beneficiarios" y muestra que el fondo no es solo de una empresa.
- **No se puede decir cuánto del fondo viene de la empresa.** Ningún incremento coincide con 1,814,716.28: +2,705,628.67 (6-oct), +187,065.00 (21-nov), +241,443.50 (dic). El primero podría contenerlo.
- Tres lecturas siguen abiertas: (1) la empresa depositó y está dentro del incremento del 6-oct; (2) la empresa pagó directo al contratista o entregó la obra y el contrato municipal es otra cosa; (3) la obra se pagó con dinero municipal y la aportación no entró.

## Dónde está el registro que lo resuelve

| Documento | Dónde | Estado |
|---|---|---|
| Auxiliar contable del fondo 1723913100, ejercicio 2023 (cada depósito con fecha y nombre) | Tesorería de Salamanca; no se publica | No disponible en línea |
| Estado analítico de ingresos y "relación de cuentas bancarias productivas", 4.º trimestre 2023 | transparencia.salamanca.gob.mx/Armonizacion-Contable/Municipio_Centralizado/2023/4to_Trim_2023.html | El sitio corta la conexión desde este servidor (el proxy sí la permite); abrir con el navegador del usuario |
| Cuenta pública 2023 | cuentapublica.salamanca.gob.mx | 403 desde aquí; navegador del usuario |
| Expediente del contrato 026-2023 (suficiencia presupuestal: dice el fondo) | Carpeta de Drive enlazada en la plataforma | Según el navegador del usuario, el PDF no está en la carpeta |
| Anexos del oficio TMS-1188/2023 (justificación de la 6.ª modificación) | Secretaría del Ayuntamiento | No publicado |
| Informe de resultados de la cuenta pública 2023 | Auditoría Superior del Estado | Pantalla de verificación; no se automatiza |

Búsquedas hechas hoy: tres en buscador (sin documento contable indexado); El Sol de Salamanca devolvió 403 y no se insistió; los libros contables que ya teníamos con ese número de fondo son de Apaseo el Alto, no de Salamanca.

## Añadido el 24-dic-2026: cotejo en imagen del fondo privado en el Periódico Oficial y auditoría federal 2023

El navegador del usuario reportó tres páginas; las cotejé yo en la imagen de mis propias copias del Periódico Oficial (ids 16285, 16317 y 16504).

| Modificación | Periódico Oficial | Página | Fondo 1723913100 "TRANSFER SEC PRIV 23" | Estado |
|---|---|---|---|---|
| 6.ª | 14-nov-2023 | 82 | $3,666,094.67 | Visto en imagen por mí |
| 7.ª | 4-dic-2023 | 70 | $3,853,159.67 | Visto en imagen por mí |
| 8.ª | 30-ene-2024 | 150 | $4,094,603.17 | Visto en imagen por mí |
| 9.ª | 30-ene-2024 | 160 | $4,094,603.17 | Por mi OCR, sin ver la imagen |

- En las tres páginas los fondos vecinos no cambian: 1722912100 "CONVENIO PARAMUNICIP" $9,068,731.89 y 1722913100 "CONVENIO BENEFICIARI" $835,353.68.
- Las páginas 70 y 150 traen el acuerdo con la votación de 9 a 6 y los seis nombres en contra, igual que las actas.
- Ninguna de las tres páginas nombra a la empresa ni explica el origen del dinero.
- [CÁLCULO] El fondo creció $187,065.00 entre la 6.ª y la 7.ª, y $241,443.50 entre la 7.ª y la 8.ª. La publicación más temprana que tengo con el fondo en $3,666,094.67 es la 6.ª, aprobada el 6-oct-2023; el boletín del convenio es de octubre de 2023 (día no establecido en la copia; la prensa lo fecha el 27-oct-2023 según el navegador).

### Auditoría federal 2023 a Salamanca (leída por mí)

Auditoría Superior de la Federación, n.º 1058, "Participaciones Federales a Municipios", cuenta pública 2023. 16 páginas con texto. SHA-256 `bc9438edf7d93121319162f02d1516879c0c9fa6c5bcb98576cf95b151bf5690`. Copia en `evidencia/asf/`.

- Revisó cuatro contratos de obra por 92,898.6 miles de pesos: DGOP/LP/LE/RM/020-2023 (paso superior de ferrocarril, 90,421.9) y DGOP/AD/LE/RM/076, 079 y 080-2023 (espacios públicos).
- **El contrato 026-2023 del camino no está en la muestra.** La auditoría solo cubre obra pagada con participaciones federales; un camino pagado con el fondo privado quedaría fuera de su alcance por definición.
- Observó expedientes incompletos en los cuatro (cotizaciones, constancias fiscales, actas de entrega sin firma de la contraloría).
- No menciona El Divisador ni a la empresa.

### Reportado por el navegador, sin cotejar por mí

- El Congreso del Estado tendría copias certificadas de siete modificaciones presupuestales de 2023, turnadas a la Auditoría Superior del Estado.
- El Sol de Salamanca del 27-oct-2023 confirma convenio y monto (no se guardó copia).
- Entre el 1 y el 31 de octubre de 2023 solo hubo sesiones de Ayuntamiento el 6 y el 20; no se localizó la autorización del convenio.
- En el Drive de contratos del municipio solo están los contratos 066 a 089 de 2023.

### Congreso del Estado: qué hay publicado (leído por mí, 24-dic-2026)

Extracto de comunicaciones recibidas en Pleno, 29-feb-2024, punto 3.14 (`congreso-gto.s3.amazonaws.com/uploads/orden_archivo/archivo/32670/03__Extracto_-_29_febrero_2024.pdf`, SHA-256 `bd704e759a5e08801fd0a68c447a6c140cd3ef6c3b960e64484b30dedbb0bae6`, con texto):

> "La tesorera municipal de Salamanca, Gto., remite copias certificadas de la octava y novena modificaciones al presupuesto de egresos para el ejercicio fiscal 2023." Trámite: "Enterados y se remite a la Auditoría Superior del Estado de Guanajuato."

- Coincide con el oficio TMS/0204/2024 que encabeza el acta 55.ª.
- **El Congreso publica el extracto, no los documentos.** Las copias certificadas con sus anexos quedaron en el Congreso y en la Auditoría Superior del Estado; no localicé que estén en línea.
- El sitio del Congreso sí abre desde este servidor; se pueden revisar los extractos de las otras modificaciones (cuarta a séptima) para fechar cada envío.
