def dijkstra(G, S0):
    # Initialisation 
    d = {}  # distances
    p = {}  # précédents
    E = []  # ensemble des sommets à traiter

    for s in G:
        if s == S0:
            d[s] = 0
            p[s] = S0
        else:
            d[s] = float('inf')
            p[s] = None
        E.append(s)

    # Traitement
    while E:
        # Trouver le sommet s avec la distance minimale
        s_min = E[0]
        for s in E:
            if d[s] < d[s_min]:
                s_min = s

        s = s_min
        E.remove(s)

        # Pour chaque voisin t de s
        for (t, poids) in G[s]:
            if t in E and d[s] + poids < d[t]:
                d[t] = d[s] + poids
                p[t] = s

    return p, d


def cycle_multiple_de_3(graphe):
    etat = {}  # sommet  0, 1 ou 2
    file = []     # file pour BFS

    for sommet in graphe:
        if sommet not in etat:
            file.append((sommet, 0))  # (sommet, etzt)

            while file:
                u, c = file.pop(0) 
                if u in etat:
                    if etat[u] != c:
                        return True  # conflit de etat  cycle multiple de 3
                    continue
                etat[u] = c
                for v in graphe[u]:
                    file.append((v, (c + 1) % 3))

    return False  # aucun conflit détecté








adj_list = {
    'A': [('B', 3), ('E', 2), ('D', 1)],
    'B': [('C', 1), ('F', 0)],
    'C': [('F', 0)],
    'D': [('B', 2), ('E', 0)],
    'E': [('B', 1), ('F', 2), ('C', 3)],
    'F': []

}


graphe = {
    'A': ['B', 'F'],
    'B': ['A', 'C'],
    'C': ['B', 'D'],
    'D': ['C', 'E'],
    'E': ['D', 'F'],
    'F': ['E', 'A'] 
}


# Test depuis le sommet "A"
p, d = dijkstra(adj_list, "A")

# Affichage des résultats
print("Distances minimales depuis A :")
for sommet in sorted(d):
    print(f"A -> {sommet} = {d[sommet]}")

print("\nPrédécesseurs :")
for sommet in sorted(p):
    print(f"{sommet} <- {p[sommet]}")


# Test
if cycle_multiple_de_3(graphe):
    print("\nLe graphe contient un cycle de longueur multiple de 3.")
else:
    print("Le graphe ne contient pas de cycle de longueur multiple de 3.")
