from abc import ABC, abstractmethod

# Author: Ironildo Junior - 2312082021

class Grafo(ABC):
    @abstractmethod
    def numero_de_vertices(self):
        pass

    @abstractmethod
    def numero_de_arestas(self):
        pass

    @abstractmethod
    def sequencia_de_graus(self):
        pass

    @abstractmethod
    def adicionar_aresta(self, u, v):
        pass

    @abstractmethod
    def remover_aresta(self, u, v):
        pass

    @abstractmethod
    def imprimir(self):
        pass

    @abstractmethod
    def is_simples(self): 
        pass

    @abstractmethod
    def is_nulo(self): 
        pass

    @abstractmethod
    def is_completo(self): 
        pass

    @abstractmethod
    def get_vertices(self): 
        pass
    @abstractmethod
    def get_arestas(self): 
        pass
    @abstractmethod
    def is_subgrafo(self, outro_grafo): 
        pass
    @abstractmethod
    def is_subgrafo_gerador(self, outro_grafo): 
        pass
    @abstractmethod
    def is_subgrafo_induzido(self, outro_grafo): 
        pass
    @abstractmethod
    def is_isomorfo(self, outro_grafo): 
        pass