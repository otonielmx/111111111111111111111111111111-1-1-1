1. Añade una fila por hecho al final de `eventos.csv` (UTF-8; entre comillas si el texto lleva comas); `id` puede quedar vacío y no se nombra a particulares.
2. `fecha_iso` es AAAA-MM-DD, AAAA-MM, AAAA o vacío (lo impreciso va en `fecha_texto`); estados y municipios múltiples se separan con `;`, escritos igual que en las filas existentes.
3. Llena `fuente`, `etiqueta`, `cotejo` («cotejado por el autor» solo si consta) y `origen`; correcciones y contradicciones van en `nota`, sin borrar el dato de la otra fuente.
4. Regenera con `python3 -I lineas_de_tiempo/generar.py` desde la raíz del repositorio; si hay fecha inválida o id repetido avisa y no genera nada.
5. No edites a mano los tres `LINEA_DE_TIEMPO_*.md`: se sobrescriben en cada corrida.
