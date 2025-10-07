from GrafoEsparso import GrafoEsparso;

g = GrafoEsparso(['A', 'B', 'C', 'D', 'E'])
g.adicionar_aresta('A', 'B', 4)
g.adicionar_aresta('A', 'C', 2)
g.adicionar_aresta('B', 'C', 5)
g.adicionar_aresta('B', 'D', 10)
g.adicionar_aresta('C', 'D', 3)
g.adicionar_aresta('C', 'E', 7)
g.adicionar_aresta('D', 'E', 1)

g.imprimir()
g.kruskal()