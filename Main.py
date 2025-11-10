# from GrafoEsparso import GrafoEsparso;


# g = GrafoEsparso(['A', 'B', 'C', 'D', 'E'])
# g.adicionar_aresta('A', 'B', 4)
# g.adicionar_aresta('A', 'C', 2)
# g.adicionar_aresta('B', 'C', 5)
# g.adicionar_aresta('B', 'D', 10)
# g.adicionar_aresta('C', 'D', 3)
# g.adicionar_aresta('C', 'E', 7)
# g.adicionar_aresta('D', 'E', 1)

# g.imprimir()
# g.kruskal()

from GrafoEsparsoDirecional import GrafoEsparsoDirecional;

# --- Exemplo de Uso BellMan-ford ---

rotulos = ['S', 'A', 'B', 'C', 'D']

g = GrafoEsparsoDirecional(rotulos)

# 3. Adicionar todas as arestas direcionadas da imagem
g.adicionar_aresta('S', 'A', 3)
g.adicionar_aresta('S', 'B', 5)

g.adicionar_aresta('A', 'C', -5)
g.adicionar_aresta('A', 'D', 8)

g.adicionar_aresta('B', 'A', 6)
g.adicionar_aresta('B', 'C', 8)
g.adicionar_aresta('B', 'D', -9)

g.adicionar_aresta('C', 'D', -3)

g.adicionar_aresta('D', 'S', 2)

g.imprimir()

print("\n--- Executando Bellman-Ford ---")
distancias, predecessores = g.bellman_ford('S')

if distancias:
    print("\n--- Caminhos Mais Curtos ---")
    
    alvo = 'D'
    caminho = []
    custo_total = distancias[alvo]
    
    atual = alvo
    while atual is not None:
        caminho.insert(0, atual)
        if atual not in predecessores:
             break # Segurança
        atual = predecessores[atual]

    if caminho[0] == 'S':
        print(f"Caminho para '{alvo}': {' -> '.join(caminho)}")
        print(f"Custo total: {custo_total}")
    else:
        print(f"Vértice '{alvo}' não é alcançável a partir da origem 'S'.")