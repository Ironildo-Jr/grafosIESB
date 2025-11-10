from Grafo import Grafo

# Author: Ironildo Junior - 2312082021

class GrafoEsparso(Grafo):
    def __init__(self, rotulos=[]):
        self.rotulos = rotulos
        self.num_vertices = len(rotulos)
        self.lista = [[] for _ in range(self.num_vertices)]

    def numero_de_vertices(self):
        return self.num_vertices
    
    def numero_de_arestas(self):
        count = 0
        for u in range(self.num_vertices):
            count += len(self.lista[u])
        return count // 2  # pois cada aresta aparece duas vezes (u→v e v→u)
    
    def sequencia_de_graus(self):
        return [len(self.lista[u]) for u in range(self.num_vertices)]

    # 🔹 Agora aceita um peso opcional (default = 1)
    def adicionar_aresta(self, u, v, peso=1):
        indice_u = self.rotulos.index(u)
        indice_v = self.rotulos.index(v)

        # Evita duplicação
        if not any(viz == v for viz, _ in self.lista[indice_u]):
            self.lista[indice_u].append((v, peso))
            self.lista[indice_v].append((u, peso))
            print(f'Adicionando aresta entre {u} e {v} com peso {peso}')
        else:
            print(f'Aresta entre {u} e {v} já existe!')

    def remover_aresta(self, u, v):
        indice_u = self.rotulos.index(u)
        indice_v = self.rotulos.index(v)

        self.lista[indice_u] = [(viz, p) for viz, p in self.lista[indice_u] if viz != v]
        self.lista[indice_v] = [(viz, p) for viz, p in self.lista[indice_v] if viz != u]
        print(f'Removendo aresta entre {u} e {v}')

    def imprimir(self):
        print("Lista de Adjacência (com pesos):")
        for u in range(self.num_vertices):
            vizinhos = ", ".join([f"({v}, peso={p})" for v, p in self.lista[u]])
            print(f"{self.rotulos[u]} -> {vizinhos}")

    def is_simples(self): 
        for u in range(self.num_vertices):
            if any(v == self.rotulos[u] for v, _ in self.lista[u]):  # laço
                return False
        return True
    
    def is_nulo(self): 
        return all(len(self.lista[u]) == 0 for u in range(self.num_vertices))
    
    def is_completo(self):
        if not self.is_simples():
            return False
        for u in range(self.num_vertices):
            if len(self.lista[u]) != self.num_vertices - 1:
                return False
        return True
    
    def get_vertices(self):
        return self.rotulos
    
    def get_arestas(self):
        """Retorna lista de arestas únicas no formato (u, v, peso)."""
        arestas = []
        visitado = set()
        for u in range(self.num_vertices):
            for v, peso in self.lista[u]:
                if (v, self.rotulos[u]) not in visitado:
                    arestas.append((self.rotulos[u], v, peso))
                    visitado.add((self.rotulos[u], v))
        return arestas
    
    def is_subgrafo(self, outro_grafo):
        if self.num_vertices > outro_grafo.numero_de_vertices():
            return False
        for u in range(self.num_vertices):
            for v, _ in self.lista[u]:
                if not any(viz == v for viz, _ in outro_grafo.lista[self.rotulos.index(self.rotulos[u])]):
                    return False
        return True
    
    def is_subgrafo_gerador(self, outro_grafo):
        return self.is_subgrafo(outro_grafo) and self.numero_de_vertices() == outro_grafo.numero_de_vertices()
    
    def is_subgrafo_induzido(self, outro_grafo):
        if not self.is_subgrafo(outro_grafo):
            return False
        for u in range(self.num_vertices):
            for v, _ in outro_grafo.lista[outro_grafo.rotulos.index(self.rotulos[u])]:
                if v in self.rotulos and not any(viz == v for viz, _ in self.lista[u]):
                    return False
        return True
    
    def is_isomorfo(self, outro_grafo): 
        if self.numero_de_vertices() != outro_grafo.numero_de_vertices():
            return False
        if self.numero_de_arestas() != outro_grafo.numero_de_arestas():
            return False
        if sorted(self.sequencia_de_graus()) != sorted(outro_grafo.sequencia_de_graus()):
            return False
        for u in range(self.num_vertices):
            if sorted(self.lista[u]) != sorted(outro_grafo.lista[u]):
                return False
        return True
    
    def colorir_grafo(self):
        cores = {}
        for u in range(self.num_vertices):
            cores_usadas = set()
            for v, _ in self.lista[u]:
                if v in cores:
                    cores_usadas.add(cores[v])
            cor = 1
            while cor in cores_usadas:
                cor += 1
            cores[self.rotulos[u]] = cor
        return [cores, max(cores.values())]
    
    def kruskal(self):
        """Executa o algoritmo de Kruskal e retorna (peso_total, arestas_MST)"""
        
        arestas = self.get_arestas()
        arestas.sort(key=lambda x: x[2])

        pai = {rotulo: rotulo for rotulo in self.rotulos}
        rank = {rotulo: 0 for rotulo in self.rotulos}

        def encontrar(vertice):
            if pai[vertice] != vertice:
                pai[vertice] = encontrar(pai[vertice])
            return pai[vertice]

        def unir(u, v):
            raiz_u = encontrar(u)
            raiz_v = encontrar(v)
            if raiz_u == raiz_v:
                return False
            if rank[raiz_u] < rank[raiz_v]:
                pai[raiz_u] = raiz_v
            elif rank[raiz_u] > rank[raiz_v]:
                pai[raiz_v] = raiz_u
            else:
                pai[raiz_v] = raiz_u
                rank[raiz_u] += 1
            return True

        arvore_minima = []
        peso_total = 0

        for u, v, peso in arestas:
            if unir(u, v):
                arvore_minima.append((u, v, peso))
                peso_total += peso

            if len(arvore_minima) == self.num_vertices - 1:
                break

        print("\nÁrvore Geradora Mínima (Kruskal):")
        for u, v, p in arvore_minima:
            print(f"{u} -- {v} (peso {p})")
        print(f"Peso total: {peso_total}\n")

        return peso_total, arvore_minima