from itertools import combinations

grupos = ["Grupo 1", "Grupo 2", "Grupo 3"]

for grupo_a, grupo_b in combinations(grupos, 2):
    print(grupo_a, "x", grupo_b)