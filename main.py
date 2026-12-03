import time
from algos import (
    bellman_ford,
    charger_graphe,
    dijkstra,
    dijkstra_naif,
    floyd_warshall,
    generer_graphe,
    kruskal,
    parcours_bfs,
)

sommets, adj, aretes = charger_graphe("links.csv", colonne_poids="latency_ms")

print("1. BFS :", parcours_bfs(adj, "CLOUD"))
print("2. Dijkstra CLOUD -> CI-DAL :", dijkstra(adj, "CLOUD", "CI-DAL"))

aretes_cout = [{**a, "weight": a["cost"]} for a in aretes if a["active"]]
_, cout_mst, connexe = kruskal(sommets, aretes_cout)
print("3. Kruskal cout total :", cout_mst, "| connexe :", connexe)

dist_fw, _ = floyd_warshall(sommets, aretes)
print("4. Floyd-Warshall calcule sur", len(sommets), "sommets")

aretes_panne = [a for a in aretes if {a["source"], a["target"]} != {"CLOUD", "CI-DAL"}]
dist_bf, _ = bellman_ford(sommets, aretes_panne, "CLOUD")
print("5. Latence CLOUD -> CI-DAL apres panne :", dist_bf["CI-DAL"], "ms")

print("
--- Temps d'execution (seed=2027) ---")
for n in (10, 50, 100, 400):
    s_test, adj_test, a_test = generer_graphe(n, seed=2027)
    t0 = time.perf_counter()
    dijkstra(adj_test, s_test[0], s_test[-1])
    t_tas = (time.perf_counter() - t0) * 1000

    t1 = time.perf_counter()
    dijkstra_naif(adj_test, s_test[0], s_test[-1])
    t_naif = (time.perf_counter() - t1) * 1000

    print(f"V={n} | E={len(a_test)} | Tas={t_tas:.3f} ms | Naif={t_naif:.3f} ms")
