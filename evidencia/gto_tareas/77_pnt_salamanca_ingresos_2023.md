# Tarea 77. Salamanca en la PNT: ingresos recibidos 2023 (formato 48520)

Recibido del usuario el 24-dic-2026, exportado con TLAMA. Archivo `evidencia/pnt_tlama/salamanca_ingresos-recibidos_2023_formato-48520.json`, SHA-256 `31f157b869c86df9a29a35b49543578169ff1408b27549012c34e9c9e8f4daf1`. Leído completo por mí: 102 filas. [OFICIAL, exportación de la Plataforma Nacional de Transparencia; no cotejado contra la plataforma, que no se automatiza]

## Qué responde

**El formato no registra ninguna aportación privada en 2023.** Cero menciones de TransCanada, TC Energy, la transportadora, sector privado, donativo, donación, aportación, El Divisador o el fondo 1723913100. El único renglón de convenios es "Convenios con la Federación", por 8,198.08.

Contraste con lo ya documentado: el presupuesto 2023 publicado en el Periódico Oficial sí tiene el fondo 1723913100 "TRANSFER SEC PRIV 23", que llegó a 4,094,603.17. Ese dinero no aparece desglosado aquí. Puede estar dentro de "Aprovechamientos" (11,021,420.61 al tercer trimestre; 13,458,625.25 al cuarto), a nombre de "CONTRIBUYENTES". **No está comprobado que esté ahí.**

## Defectos del formato (trampas)

| Defecto | Cuántas filas | Ejemplo |
|---|---|---|
| El hipervínculo no lleva al destino del ingreso, sino a una página genérica | 33 | Página de la unidad de acceso |
| El hipervínculo del cuarto y tercer trimestre lleva a la página del **segundo** trimestre | 42 | `2do_Trim_2023.html` en filas de octubre a diciembre |
| Hipervínculo vacío o solo "https://" | 11 | - |
| Quien entrega es "CONTRIBUYENTES", sin identificar | 20 | Impuestos, derechos, productos y aprovechamientos |
| Fila de relleno | 1 | "n/a", monto 1, fecha 01/01/2000 |
| Filas repetidas exactas | 15 pares | Segundo trimestre, capturado dos veces |
| Periodo que termina en día 1 | 13 | "01/01/2023 a 01/03/2023" |
| Fecha del ingreso fuera del periodo informado | 28 | Segundo trimestre con fecha 31/03/2023 |
| Cifra copiada de otro renglón | 1 | "Productos" del segundo trimestre: 193,475,470.6, igual a "Impuestos"; en la fila repetida dice 6,672,945.11 |
| Misma cifra en dos conceptos | 1 | IEPS e IEPS gasolina y diésel, primer trimestre: 1,984,920.04 |

Varias notas del propio municipio lo reconocen: "cantidades a modificación debido al cierre de trimestre y problemas con el sistema" y "hasta que dichos enlaces se encuentren publicados no se tienen los hipervínculos".

## Lectura

- El formato está publicado, pero no permite saber quién entregó dinero al municipio ni a qué se destinó. Para el convenio del camino a El Divisador no sirve ni para confirmar ni para descartar.
- No se afirma ocultamiento: es un formato mal llenado. El dato existe en el presupuesto; lo que falta es el desglose por aportante.

## Qué otro formato sirve

De la misma plataforma, para Salamanca 2023 y 2024: donaciones en dinero y en especie recibidas (si el sujeto lo reporta), convenios de coordinación y concertación con el sector privado, contratos de obra pública, inventario de bienes inmuebles y altas y bajas, y actas de sesiones.
