# Punto 13 B. El Marqués: intento de actas y gacetas (23-dic-2026)

## Resumen (diez líneas)
1. transparencia.elmarques.gob.mx ya no dio 403 desde el proxy: la raíz respondió 302 a /usuarios.
2. /usuarios respondió 200, pero es una página de verificación: "One moment, please... Please wait while your request is being verified..." (12,043 bytes).
3. No la eludí (sin Playwright, Firecrawl ni cachés) y no hice más peticiones a ese sitio. No se leyó ninguna gaceta ni acta de ahí.
4. En elmarques.gob.mx, /gacetas/ solo enlaza a ese subdominio.
5. La biblioteca de medios (340 PDF con la búsqueda "Gaceta") no mostró gacetas identificables de oct-2021 en adelante.
6. Búsquedas en las noticias del municipio (empresa, gasoducto, desincorpora, donativo, Libertadores): no localicé nota sobre la venta, el pago ni los 15.5 millones.
7. Pago de 1,450,000: sigue sin constar.
8. Escritura, notario, votación de cabildo del 11-nov-2021 y motivo de la baja del código 01-01-00-00-03-090: no localizados.
9. No hay hallazgos nuevos sobre el fondo; el informe 13 queda sin cambios.
10. Ruta: una persona abre el subdominio en su navegador y baja gacetas y actas 2021-2024.

## Hallazgos
| Fecha de consulta | Hecho | Fuente | Etiqueta |
|---|---|---|---|
| 23-dic-2026 10:30 (fecha del servidor, GMT) | Raíz: HTTP 302, "Location: usuarios" | https://transparencia.elmarques.gob.mx/ | [OFICIAL], leído en la fuente |
| 23-dic-2026 | HTTP 200 con pantalla de verificación, sin contenido | https://transparencia.elmarques.gob.mx/usuarios | [OFICIAL], leído en la fuente |
| 23-dic-2026 | La página de gacetas remite al subdominio de transparencia | https://elmarques.gob.mx/gacetas/ | [OFICIAL], leído en la fuente |

No hay citas documentales ni páginas nuevas que aportar. Las citas vigentes (acuerdo en La Sombra de Arteaga 17, 4-mar-2022, p.4831-4855) están en 13_el_marques_pago_valor.md; no las releí. El donativo de 15.5 millones consta en la sección 5 quatervicies del expediente; tampoco lo releí en la fuente.

## No se pudo establecer
- Pago de 1,450,000 (recibo, póliza, fecha).
- Escritura, notario e inscripción.
- Votación de cabildo del 11-nov-2021.
- Informe del punto OCTAVO, desincorporación posterior y baja del inventario.
- Actas, depósito y destino del donativo de 15.5 millones.
- Los nombres de archivo de la biblioteca de medios solo se revisaron por nombre; no abrí los PDF sin sufijo de administración (numerados 1 a 83, subidos en abril de 2022, que por numeración y fecha parecen anteriores a oct-2021 [SIN VERIFICAR]).
- Los buscadores de WordPress del municipio son limitados: la ausencia no prueba que no exista la nota.

## Hosts bloqueados
- transparencia.elmarques.gob.mx: el proxy ya lo permite, pero el sitio pide verificación. Se detuvo ahí (2 peticiones: raíz y su redirección).

## Consultas que requieren trabajo manual
1. En navegador, en https://transparencia.elmarques.gob.mx/usuarios: gacetas y actas de cabildo oct-2021 a 2024. Empezar por el acta del 11-nov-2021 (votación) y la del 11-feb-2022 (donativo).
2. El expediente (línea 707) cita un archivo directo de ese subdominio (Gaceta_06.pdf, 2021). No lo pedí. La misma persona puede buscar ahí la numeración 2021-2024.
3. Finanzas y Tesorería (auxiliar de Productos 2021-2024), Control Patrimonial y Registro Público (folio 621527/1), como en el informe 13. Sin redactar ni enviar solicitudes.
