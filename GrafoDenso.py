from Grafo import Grafo

# Author: Ironildo Junior - 2312082021

class GrafoDenso(Grafo):
    def __init__(self, rotulos):
        self.rotulos = rotulos
        self.num_vertices = len(rotulos)
        self.matriz = [[0 for _ in range(self.num_vertices)] for _ in range(self.num_vertices)]

    def numero_de_vertices(self):
        return self.num_vertices
    
    def numero_de_arestas(self):
        count = 0
        for u in range(self.num_vertices):
            for v in range(u + 1, self.num_vertices):
                if self.matriz[u][v] == 1:
                    count += 1
        return count
    
    def sequencia_de_graus(self):
        graus = []
        for u in range(self.num_vertices):
            graus.append(sum(self.matriz[u]))
        return graus

    def adicionar_aresta(self, u, v):
        self.matriz[u][v] = 1
        self.matriz[v][u] = 1
        print(f'Adicionando aresta entre {self.rotulos[u]} e {self.rotulos[v]}')

    def remover_aresta(self, u, v):
        self.matriz[u][v] = 0
        self.matriz[v][u] = 0
        print(f'Removendo aresta entre {self.rotulos[u]} e {self.rotulos[v]}')

    def imprimir(self):
        print("Matriz de Adjacência:")
        print("    " + " ".join(self.rotulos))
        for u in range(self.num_vertices):
            msg = ''
            for v in range(self.num_vertices):
                msg += str(self.matriz[u][v]) + " "
            print(self.rotulos[u] + " | " + msg)

    def is_simples(self): 
        for u in range(self.num_vertices):
            if self.matriz[u][u] == 1:
                return False
        return True
    
    def is_nulo(self): 
        for u in range(self.num_vertices):
            for v in range(self.num_vertices):
                if self.matriz[u][v] == 1:
                    return False
        return True
    
    def is_completo(self):
        if not self.is_simples():
            return False
        for u in range(self.num_vertices):
            for v in range(self.num_vertices):
                if u != v and self.matriz[u][v] == 0:
                    return False
        return True

    def get_vertices(self): 
        return self.rotulos
    
    def get_arestas(self):
        arestas = []
        for u in range(self.num_vertices):
            for v in range(u + 1, self.num_vertices):
                if self.matriz[u][v] == 1:
                    arestas.append((self.rotulos[u], self.rotulos[v]))
        return arestas
    
    def is_subgrafo(self, outro_grafo):
        if self.num_vertices > outro_grafo.numero_de_vertices():
            return False
        for u in range(self.num_vertices):
            for v in range(self.num_vertices):
                if self.matriz[u][v] == 1 and outro_grafo.matriz[u][v] == 0:
                    return False
        return True
    
    def is_subgrafo_gerador(self, outro_grafo): 
        if not self.is_subgrafo(outro_grafo):
            return False
        if self.numero_de_vertices() != outro_grafo.numero_de_vertices():
            return False
        return True
    
    def is_subgrafo_induzido(self, outro_grafo):
        if not self.is_subgrafo(outro_grafo):
            return False
        for u in range(self.num_vertices):
            for v in range(self.num_vertices):
                if self.matriz[u][v] == 0 and outro_grafo.matriz[u][v] == 1:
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
            for v in range(self.num_vertices):
                if self.matriz[u][v] != outro_grafo.matriz[u][v]:
                    return False
        return True