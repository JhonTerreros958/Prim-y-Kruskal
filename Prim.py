import heapq


class Grafo:

    # Constructor
    def __init__(self):

        self.grafo = {}


    # Agregar aristas
    def agregar_arista(self, origen, destino, peso):

        if origen not in self.grafo:
            self.grafo[origen] = []

        if destino not in self.grafo:
            self.grafo[destino] = []

        # Grafo no dirigido
        self.grafo[origen].append((destino, peso))
        self.grafo[destino].append((origen, peso))


    # Algoritmo de Prim
    def prim(self, inicio):

        visitados = set()

        mst = []

        costo_total = 0

        # Cola de prioridad
        cola = [(0, inicio, None)]

        while cola:

            peso, nodo_actual, padre = heapq.heappop(cola)

            if nodo_actual not in visitados:

                visitados.add(nodo_actual)

                if padre is not None:

                    mst.append((padre, nodo_actual, peso))

                    costo_total += peso

                # Recorrer vecinos
                for vecino, costo in self.grafo[nodo_actual]:

                    if vecino not in visitados:

                        heapq.heappush(
                            cola,
                            (costo, vecino, nodo_actual)
                        )

        return mst, costo_total


# =========================
# PROGRAMA PRINCIPAL
# =========================

red = Grafo()

# Agregar conexiones
red.agregar_arista('A', 'B', 7)
red.agregar_arista('A', 'C', 5)
red.agregar_arista('B', 'C', 4)
red.agregar_arista('B', 'D', 6)
red.agregar_arista('B', 'E', 9)
red.agregar_arista('C', 'F', 3)
red.agregar_arista('C', 'G', 8)
red.agregar_arista('D', 'E', 2)
red.agregar_arista('E', 'F', 11)
red.agregar_arista('F', 'G', 10)

# Ejecutar Prim
mst, costo = red.prim('A')

print("===== ÁRBOL DE EXPANSIÓN MÍNIMA - PRIM =====")

for origen, destino, peso in mst:

    print(f"{origen} - {destino} = {peso}")

print("Costo total:", costo)