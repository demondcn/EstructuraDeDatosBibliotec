# IberoBibliopyStructureDates

Prototipo academico en Python para administrar libros, usuarios, prestamos y reservas usando estructuras de datos lineales y una interfaz grafica en Tkinter inspirada en Koha.

## Actividad 3: Estructuras no lineales - Arboles

El proyecto evoluciono desde estructuras lineales hacia estructuras no lineales para fortalecer la organizacion y busqueda de la informacion bibliotecaria.

En esta etapa se implemento:

- un arbol binario de busqueda para libros ordenados por ISBN
- un arbol binario de busqueda para usuarios ordenados por ID
- un arbol jerarquico de categorias para agrupar libros segun su area

Las listas se mantienen para visualizacion y compatibilidad con la interfaz Tkinter. Las colas se conservan para reservas y la pila se mantiene para el historial de acciones. La ventaja principal de los arboles es mejorar la busqueda exacta y la organizacion de los datos, especialmente al comparar una busqueda lineal O(n) con una busqueda aproximada O(log n) en arboles balanceados.

## Estructuras usadas

- `list`: almacenamiento principal de libros, usuarios y prestamos.
- `deque`: cola de reservas por libro.
- `list` como pila: historial de acciones recientes.
- `list` de tamano fijo: categorias base de la biblioteca.

## Funcionalidades

- Registrar libros y usuarios.
- Buscar libros por titulo, autor o ISBN.
- Registrar prestamos y devoluciones.
- Administrar reservas en cola.
- Consultar historial de acciones.
- Mostrar catalogo, usuarios y prestamos activos.
- Visualizar recorridos y estadisticas de arboles.
- Mostrar organizacion jerarquica de categorias.

## Interfaz

- Barra superior y barra de circulacion inspiradas en Koha.
- Panel lateral con ficha del usuario seleccionado.
- Vista central con prestamos, catalogo, usuarios e historial.
- Formularios emergentes para registrar libros y usuarios.
- Paleta visual en negro, amarillo y tonos miel.

## Ejecucion

```bash
python main.py
```

## Pruebas

```bash
python -m unittest discover -s tests
```
