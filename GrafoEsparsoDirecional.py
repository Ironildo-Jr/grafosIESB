# Author: Ironildo Junior - 2312082021

class GrafoEsparsoDirecional():
    def __init__(self, rotulos=[]):
        self.rotulos = list(rotulos) 
        self.num_vertices = len(self.rotulos)
        self.lista = [[] for _ in range(self.num_vertices)]

    def numero_de_vertices(self):
        return self.num_vertices
    
    def numero_de_arestas(self):
        count = 0
        for u in range(self.num_vertices):
            count += len(self.lista[u])
        return count

    def adicionar_aresta(self, u, v, peso=1):
        try:
            indice_u = self.rotulos.index(u)
            self.rotulos.index(v) # Apenas para validar
        except ValueError as e:
            print(f"Erro: Rótulo não encontrado - {e}")
            return

        if not any(viz == v for viz, _ in self.lista[indice_u]):
            self.lista[indice_u].append((v, peso))
            print(f'Adicionando aresta direcionada {u} -> {v} com peso {peso}')
        else:
            print(f'Aresta {u} -> {v} já existe!')

    def remover_aresta(self, u, v):
        try:
            indice_u = self.rotulos.index(u)
            self.rotulos.index(v) # Apenas para validar
        except ValueError as e:
            print(f"Erro: Rótulo não encontrado - {e}")
            return

        self.lista[indice_u] = [(viz, p) for viz, p in self.lista[indice_u] if viz != v]
        print(f'Removendo aresta direcionada {u} -> {v}')

    def imprimir(self):
        print("\nLista de Adjacência (Grafo Direcionado):")
        for u in range(self.num_vertices):
            vizinhos = ", ".join([f"({v}, peso={p})" for v, p in self.lista[u]])
            print(f"{self.rotulos[u]} -> {vizinhos}")

    def get_arestas(self):
        arestas = []
        for u_idx in range(self.num_vertices):
            rotulo_u = self.rotulos[u_idx]
            for v_rotulo, peso in self.lista[u_idx]:
                arestas.append((rotulo_u, v_rotulo, peso))
        return arestas

    def bellman_ford(self, rotulo_origem):
        """
        Encontra o caminho mais curto da 'origem' para todos os outros vértices
        usando o algoritmo de Bellman-Ford.
        Detecta ciclos de peso negativo.

        Retorna: (dicionario_distancias, dicionario_predecessores)
                 ou (None, None) se houver um ciclo negativo.
        """
        try:
            self.rotulos.index(rotulo_origem)
        except ValueError:
            print(f"Erro: Vértice de origem '{rotulo_origem}' não existe no grafo.")
            return None, None

        # 1. Inicialização
        distancias = {rotulo: float('inf') for rotulo in self.rotulos}
        predecessores = {rotulo: None for rotulo in self.rotulos}
        distancias[rotulo_origem] = 0

        todas_arestas = self.get_arestas()

        # 2. Relaxar arestas V-1 vezes
        for _ in range(self.num_vertices - 1):
            trocou = False
            for u_rot, v_rot, peso in todas_arestas:
                # Se o vértice de origem 'u' foi alcançado
                if distancias[u_rot] != float('inf'):
                    # Tenta relaxar a aresta (u, v)
                    if distancias[u_rot] + peso < distancias[v_rot]:
                        distancias[v_rot] = distancias[u_rot] + peso
                        predecessores[v_rot] = u_rot
                        trocou = True
            # Otimização: Se nenhuma distância mudou em uma iteração, podemos parar
            if not trocou:
                break
        
        # 3. Verificar ciclos de peso negativo
        for u_rot, v_rot, peso in todas_arestas:
            if distancias[u_rot] != float('inf'):
                if distancias[u_rot] + peso < distancias[v_rot]:
                    print("\nERRO: O grafo contém um ciclo de peso negativo.")
                    print(f"  A aresta {u_rot} -> {v_rot} (peso {peso}) pode ser relaxada.")
                    return None, None # Indica falha

        print(f"\nResultados do Bellman-Ford (Origem: {rotulo_origem}):")
        print("Distâncias:", distancias)
        print("Predecessores:", predecessores)
        
        return distancias, predecessores