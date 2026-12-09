
from collections import deque

# Representacao do grafo usando lista de adjacencia
grafo = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}



def busca_em_largura(grafo, inicio):
    # Fila utilizada pelo algoritmo
    fila = deque([inicio])

    # Conjunto de vertices ja visitados
    visitados = {inicio}

    # Guarda a ordem em que os vertices sao visitados
    ordem_visita = []

    # Guarda a distancia de cada vertice em relacao ao inicio
    distancias = {inicio: 0}

    # Guarda o vertice anterior para reconstruir caminhos
    predecessores = {inicio: None}

    while fila:
        # Retira o primeiro elemento da fila
        atual = fila.popleft()

        # Registra o vertice visitado
        ordem_visita.append(atual)

        # Percorre os vizinhos do vertice atual
        for vizinho in grafo[atual]:

            if vizinho not in visitados:
                visitados.add(vizinho)

                # Adiciona o vizinho ao final da fila
                fila.append(vizinho)

                # Calcula a distancia
                distancias[vizinho] = distancias[atual] + 1

                # Registra o predecessor
                predecessores[vizinho] = atual

    return ordem_visita, distancias, predecessores


def encontrar_caminho(predecessores, destino):
    caminho = []
    atual = destino

    while atual is not None:
        caminho.append(atual)
        atual = predecessores[atual]

    caminho.reverse()
    return caminho


# Programa principal
print("ALGORITMO DE BUSCA EM LARGURA")

print("\nVertices disponiveis:", ", ".join(grafo.keys()))

inicio = input("\nDigite o vertice inicial: ").upper()
destino = input("Digite o vertice de destino: ").upper()

if inicio not in grafo or destino not in grafo:
    print("\nErro: vertice inexistente")

else:
    ordem, distancias, predecessores = busca_em_largura(
        grafo, inicio
    )

    print("\n--- RESULTADO DA BUSCA ---")

    print("Ordem de visita:", " -> ".join(ordem))

    print("\nDistancias a partir de", inicio + ":")

    for vertice in distancias:
        print(f"{inicio} ate {vertice}: {distancias[vertice]} aresta(s)")

    print("\n--- MENOR CAMINHO ---")

    if destino in distancias:
        caminho = encontrar_caminho(predecessores, destino)

        print("Caminho encontrado:", " -> ".join(caminho))
        print("Quantidade de arestas:", distancias[destino])
    else:
        print("Nao existe caminho entre os vertices.")
