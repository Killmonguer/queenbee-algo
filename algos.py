import csv
import heapq
import math
import random


def charger_graphe(chemin_csv, colonne_poids="latency_ms"):
    with open(chemin_csv, mode="r", encoding="utf-8") as f:
        lignes = list(csv.DictReader(f))
    if not lignes:
        raise ValueError("Fichier CSV vide")

    sommets = set()
    aretes = []
    for ligne in lignes:
        src = ligne["source"].strip()
        dst = ligne["target"].strip()
        sommets.add(src)
        sommets.add(dst)

        actif = ligne["active"].strip().lower() == "true"
        poids = float(ligne[colonne_poids])
        aretes.append({
            "source": src,
            "target": dst,
            "cost": float(ligne["cost"]),
            "latency_ms": float(ligne["latency_ms"]),
            "weight": poids,
            "active": actif,
        })

    liste_sommets = sorted(sommets)
    adj = {s: [] for s in liste_sommets}
    for a in aretes:
        if a["active"]:
            adj[a["source"]].append((a["target"], a["weight"]))
            adj[a["target"]].append((a["source"], a["weight"]))
    return liste_sommets, adj, aretes


def generer_graphe(nb_sommets, seed=2027):
    hasard = random.Random(seed)
    sommets = ["CLOUD" if i == 0 else f"RUCHE_{i}" for i in range(nb_sommets)]
    aretes = []

    for i in range(1, nb_sommets):
        parent = sommets[hasard.randrange(0, i)]
        poids = round(hasard.uniform(1.0, 50.0), 2)
        aretes.append({"source": parent, "target": sommets[i], "weight": poids, "active": True})

    for i in range(nb_sommets):
        for j in range(i + 1, nb_sommets):
            if hasard.random() < 0.05:
                poids = round(hasard.uniform(1.0, 50.0), 2)
                aretes.append({"source": sommets[i], "target": sommets[j], "weight": poids, "active": True})

    adj = {s: [] for s in sommets}
    for a in aretes:
        adj[a["source"]].append((a["target"], a["weight"]))
        adj[a["target"]].append((a["source"], a["weight"]))
    return sommets, adj, aretes


def parcours_bfs(adj, depart):
    if not adj:
        raise ValueError("Graphe vide")
    if depart not in adj:
        raise KeyError("Sommet inconnu")

    visites = {depart}
    file = [depart]
    i = 0
    while i < len(file):
        actuel = file[i]
        i += 1
        for voisin, _ in adj[actuel]:
            if voisin not in visites:
                visites.add(voisin)
                file.append(voisin)

    isoles = [s for s in adj if len(adj[s]) == 0]
    non_atteints = [s for s in adj if s not in visites]
    return {"visites": visites, "isoles": isoles, "non_atteints": non_atteints}


def dijkstra(adj, depart, arrivee):
    if not adj:
        raise ValueError("Graphe vide")
    if depart not in adj or arrivee not in adj:
        raise KeyError("Sommet inconnu")
    for u in adj:
        for _, w in adj[u]:
            if w < 0:
                raise ValueError("Poids negatif interdit")

    dist = {s: math.inf for s in adj}
    parent = {s: None for s in adj}
    dist[depart] = 0.0
    tas = [(0.0, depart)]
    visites = 0

    while tas:
        d, u = heapq.heappop(tas)
        if d > dist[u]:
            continue
        visites += 1
        if u == arrivee:
            break
        for v, w in adj[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                parent[v] = u
                heapq.heappush(tas, (dist[v], v))

    if math.isinf(dist[arrivee]):
        return None, math.inf, visites

    chemin = []
    courant = arrivee
    while courant is not None:
        chemin.append(courant)
        courant = parent[courant]
    chemin.reverse()
    return chemin, dist[arrivee], visites


def dijkstra_naif(adj, depart, arrivee):
    if not adj:
        raise ValueError("Graphe vide")
    if depart not in adj or arrivee not in adj:
        raise KeyError("Sommet inconnu")

    dist = {s: math.inf for s in adj}
    parent = {s: None for s in adj}
    fixes = set()
    dist[depart] = 0.0

    while len(fixes) < len(adj):
        u = None
        meilleur = math.inf
        for s in adj:
            if s not in fixes and dist[s] < meilleur:
                meilleur = dist[s]
                u = s
        if u is None or math.isinf(meilleur):
            break
        fixes.add(u)
        if u == arrivee:
            break
        for v, w in adj[u]:
            if v not in fixes and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u

    if math.isinf(dist[arrivee]):
        return None, math.inf

    chemin = []
    courant = arrivee
    while courant is not None:
        chemin.append(courant)
        courant = parent[courant]
    chemin.reverse()
    return chemin, dist[arrivee]


def kruskal(sommets, aretes):
    parent = {s: s for s in sommets}

    def trouver(x):
        if parent[x] != x:
            parent[x] = trouver(parent[x])
        return parent[x]

    arbre = []
    cout_total = 0.0
    for a in sorted(aretes, key=lambda x: x["weight"]):
        ra, rb = trouver(a["source"]), trouver(a["target"])
        if ra != rb:
            parent[rb] = ra
            arbre.append(a)
            cout_total += a["weight"]

    connexe = len({trouver(s) for s in sommets}) == 1
    return arbre, round(cout_total, 2), connexe


def floyd_warshall(sommets, aretes):
    n = len(sommets)
    idx = {s: i for i, s in enumerate(sommets)}
    dist = [[math.inf] * n for _ in range(n)]
    suivant = [[None] * n for _ in range(n)]

    for i in range(n):
        dist[i][i] = 0.0
        suivant[i][i] = i

    for a in aretes:
        if not a.get("active", True):
            continue
        u, v, w = idx[a["source"]], idx[a["target"]], a["weight"]
        if w < dist[u][v]:
            dist[u][v] = dist[v][u] = w
            suivant[u][v] = v
            suivant[v][u] = u

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    suivant[i][j] = suivant[i][k]

    return dist, suivant


def bellman_ford(sommets, aretes, depart, oriente=False):
    arcs = []
    for a in aretes:
        if not a.get("active", True):
            continue
        arcs.append((a["source"], a["target"], a["weight"]))
        if not oriente:
            arcs.append((a["target"], a["source"], a["weight"]))

    dist = {s: math.inf for s in sommets}
    dist[depart] = 0.0

    for _ in range(len(sommets) - 1):
        for u, v, w in arcs:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    cycle_negatif = any(dist[u] + w < dist[v] for u, v, w in arcs)
    return dist, cycle_negatif
