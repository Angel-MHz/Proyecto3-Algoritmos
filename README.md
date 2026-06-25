# Proyecto 3 - Algoritmo de Dijkstra

## Autor

Ángel Mendoza Hernández

## Descripción

Este proyecto implementa el algoritmo de Dijkstra utilizando la biblioteca de grafos desarrollada en el Proyecto 1.

El algoritmo calcula el árbol de caminos más cortos a partir de un nodo origen y genera un nuevo grafo donde cada nodo muestra la distancia mínima calculada desde el nodo fuente.

## Estructura del proyecto

- grafo.py
- main.py
- imagenes.py
- grafos/
- README.md

## Algoritmos implementados

- Modelo de Erdős-Rényi
- Modelo de Gilbert
- Modelo Geográfico
- Modelo Barabási-Albert
- Modelo Dorogovtsev-Mendes
- Algoritmo de Dijkstra

## Salida

Para cada modelo se generan:

- Grafo original (.gv)
- Árbol de caminos mínimos mediante Dijkstra (.gv)
- Imágenes (.png) de cada uno utilizando GraphViz.

## Requisitos

- Python 3
- GraphViz

## Ejecución

Generar los grafos:

```bash
python main.py
```

Generar las imágenes:

```bash
python imagenes.py
```