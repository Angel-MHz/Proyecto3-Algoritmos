"""
from grafo import *

print("Generando grafos...")

# ==========================
# MALLA
# ==========================

grafoMalla(7,7).guardarGV("grafos/malla50.gv")
grafoMalla(14,14).guardarGV("grafos/malla200.gv")
grafoMalla(22,23).guardarGV("grafos/malla500.gv")

print("Malla OK")

# ==========================
# ERDOS-RENYI
# ==========================

grafoErdosRenyi(50,100).guardarGV("grafos/erdos50.gv")
grafoErdosRenyi(200,400).guardarGV("grafos/erdos200.gv")
grafoErdosRenyi(500,1000).guardarGV("grafos/erdos500.gv")

print("Erdos OK")

# ==========================
# GILBERT
# ==========================

grafoGilbert(50,0.08).guardarGV("grafos/gilbert50.gv")
grafoGilbert(200,0.03).guardarGV("grafos/gilbert200.gv")
grafoGilbert(500,0.01).guardarGV("grafos/gilbert500.gv")

print("Gilbert OK")

# ==========================
# GEOGRAFICO
# ==========================

grafoGeografico(50,0.20).guardarGV("grafos/geografico50.gv")
grafoGeografico(200,0.10).guardarGV("grafos/geografico200.gv")
grafoGeografico(500,0.06).guardarGV("grafos/geografico500.gv")

print("Geografico OK")

# ==========================
# BARABASI
# ==========================

grafoBarabasiAlbert(50,3).guardarGV("grafos/barabasi50.gv")
grafoBarabasiAlbert(200,3).guardarGV("grafos/barabasi200.gv")
grafoBarabasiAlbert(500,3).guardarGV("grafos/barabasi500.gv")

print("Barabasi OK")

# ==========================
# DOROGOVTSEV
# ==========================

grafoDorogovtsevMendes(50).guardarGV("grafos/dorogovtsev50.gv")
grafoDorogovtsevMendes(200).guardarGV("grafos/dorogovtsev200.gv")
grafoDorogovtsevMendes(500).guardarGV("grafos/dorogovtsev500.gv")

print("Dorogovtsev OK")

print("\n========================")
print("PROYECTO TERMINADO :D viva el prof Rolando :D")
print("========================")
"""

"""
from grafo import *

g = grafoErdosRenyi(30, 60)

arbol = g.BFS(0)

arbol.guardarGV("grafos/bfs_prueba.gv")

print("BFS generado correctamente.")
"""

"""
from grafo import *

g = grafoErdosRenyi(30,60)

arbol = g.DFS_R(0)

arbol.guardarGV("grafos/dfs_recursivo.gv")

print("DFS Recursivo generado correctamente.")
"""
"""
from grafo import *

g = grafoErdosRenyi(30,60)

arbol = g.DFS_I(0)

arbol.guardarGV("grafos/dfs_iterativo.gv")

print("DFS Iterativo generado correctamente.")
"""

"""
from grafo import *

print("===================================")
print("GENERANDO GRAFOS Y RECORRIDOS")
print("===================================")


def guardar(nombre, grafo):

    # Grafo original
    grafo.guardarGV(f"grafos/{nombre}.gv")

    # BFS
    grafo.BFS(0).guardarGV(f"grafos/{nombre}_BFS.gv")

    # DFS Recursivo
    grafo.DFS_R(0).guardarGV(f"grafos/{nombre}_DFS_R.gv")

    # DFS Iterativo
    grafo.DFS_I(0).guardarGV(f"grafos/{nombre}_DFS_I.gv")

    print(nombre, "OK")


# ==========================
# MALLA
# ==========================

guardar("malla30", grafoMalla(5,6))
guardar("malla100", grafoMalla(10,10))
guardar("malla500", grafoMalla(20,25))


# ==========================
# ERDOS
# ==========================

guardar("erdos30", grafoErdosRenyi(30,60))
guardar("erdos100", grafoErdosRenyi(100,200))
guardar("erdos500", grafoErdosRenyi(500,1000))


# ==========================
# GILBERT
# ==========================

guardar("gilbert30", grafoGilbert(30,0.15))
guardar("gilbert100", grafoGilbert(100,0.05))
guardar("gilbert500", grafoGilbert(500,0.01))


# ==========================
# GEOGRAFICO
# ==========================

guardar("geografico30", grafoGeografico(30,0.30))
guardar("geografico100", grafoGeografico(100,0.15))
guardar("geografico500", grafoGeografico(500,0.07))


# ==========================
# BARABASI
# ==========================

guardar("barabasi30", grafoBarabasiAlbert(30,3))
guardar("barabasi100", grafoBarabasiAlbert(100,3))
guardar("barabasi500", grafoBarabasiAlbert(500,3))


# ==========================
# DOROGOVTSEV
# ==========================

guardar("dorogovtsev30", grafoDorogovtsevMendes(30))
guardar("dorogovtsev100", grafoDorogovtsevMendes(100))
guardar("dorogovtsev500", grafoDorogovtsevMendes(500))


print("\n===================================")
print("TAREA 2 TERMINADA")
print("===================================")
"""

"""
from grafo import *

g = grafoErdosRenyi(10,15)

g.nodos[0].label = "Nodo Inicio"

g.guardarGV("prueba_label.gv")

print("OK")
"""

"""
from grafo import *

g = grafoErdosRenyi(30,60)

arbol = g.Dijkstra(0)

arbol.guardarGV("grafos/dijkstra_prueba.gv")

print("Dijkstra generado correctamente.")
"""


from grafo import *

print("===================================")
print("GENERANDO DIJKSTRA")
print("===================================")


def guardar(nombre, grafo):

    grafo.guardarGV(f"grafos/{nombre}.gv")

    grafo.Dijkstra(0).guardarGV(f"grafos/{nombre}_Dijkstra.gv")

    print(nombre, "OK")


# ==========================
# ERDOS
# ==========================

guardar("erdos_pocos", grafoErdosRenyi(30,60))
guardar("erdos_muchos", grafoErdosRenyi(500,1000))


# ==========================
# GILBERT
# ==========================

guardar("gilbert_pocos", grafoGilbert(30,0.15))
guardar("gilbert_muchos", grafoGilbert(500,0.01))


# ==========================
# GEOGRAFICO
# ==========================

guardar("geografico_pocos", grafoGeografico(30,0.30))
guardar("geografico_muchos", grafoGeografico(500,0.07))


# ==========================
# BARABASI
# ==========================

guardar("barabasi_pocos", grafoBarabasiAlbert(30,3))
guardar("barabasi_muchos", grafoBarabasiAlbert(500,3))


# ==========================
# DOROGOVTSEV
# ==========================

guardar("dorogovtsev_pocos", grafoDorogovtsevMendes(30))
guardar("dorogovtsev_muchos", grafoDorogovtsevMendes(500))


print("\n===================================")
print("PROYECTO 3 TERMINADO")
print("===================================")