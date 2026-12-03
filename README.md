# Projet QueenBee — Algorithmique et Complexité (M1)

## Lancement
```bash
python3 main.py
python3 -m unittest tests.py -v
```

## Contenu du dossier
- `algos.py` : lecture du CSV, BFS, Dijkstra (avec tas et naïf), Kruskal, Floyd-Warshall et Bellman-Ford.
- `main.py` : exécution des scénarios (dont la coupure `CLOUD - CI-DAL`) et mesures sur 10, 50, 100 et 400 sommets (`seed = 2027`).
- `tests.py` : tests unitaires (cas normaux et cas limites).
- `links.csv` : données des liaisons réseau.
- `TUTO.md` : guide pas à pas pour comprendre le code et préparer l'oral.
- `RAPPORT_QUEENBEE.md` : rapport complet structuré selon le sujet.
