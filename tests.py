import math
import unittest
from algos import bellman_ford, dijkstra, kruskal, parcours_bfs


class TestProjet(unittest.TestCase):
    def setUp(self):
        self.sommets = ["A", "B", "C", "D"]
        self.aretes = [
            {"source": "A", "target": "B", "weight": 4.0, "active": True},
            {"source": "A", "target": "C", "weight": 2.0, "active": True},
            {"source": "C", "target": "B", "weight": 2.0, "active": True},
            {"source": "B", "target": "D", "weight": 0.0, "active": True},
        ]
        self.adj = {s: [] for s in self.sommets}
        for a in self.aretes:
            self.adj[a["source"]].append((a["target"], a["weight"]))
            self.adj[a["target"]].append((a["source"], a["weight"]))

    def test_graphe_vide(self):
        with self.assertRaises(ValueError):
            parcours_bfs({}, "A")

    def test_sommet_inconnu(self):
        with self.assertRaises(KeyError):
            dijkstra(self.adj, "INCONNU", "B")

    def test_sommet_isole(self):
        res = parcours_bfs({**self.adj, "ISO": []}, "A")
        self.assertIn("ISO", res["isoles"])

    def test_poids_nul_et_egalite(self):
        chemin, cout, _ = dijkstra(self.adj, "A", "D")
        self.assertEqual(cout, 4.0)
        self.assertEqual(chemin[-1], "D")

    def test_inaccessible(self):
        chemin, cout, _ = dijkstra({"A": [], "B": []}, "A", "B")
        self.assertIsNone(chemin)
        self.assertTrue(math.isinf(cout))

    def test_poids_negatif(self):
        with self.assertRaises(ValueError):
            dijkstra({"A": [("B", -1.0)], "B": []}, "A", "B")

    def test_cycle_negatif(self):
        arcs = [
            {"source": "X", "target": "Y", "weight": -2.0, "active": True},
            {"source": "Y", "target": "Z", "weight": -2.0, "active": True},
            {"source": "Z", "target": "X", "weight": -2.0, "active": True},
        ]
        _, cycle = bellman_ford(["X", "Y", "Z"], arcs, "X", oriente=True)
        self.assertTrue(cycle)

    def test_kruskal(self):
        _, cout, connexe = kruskal(self.sommets, self.aretes)
        self.assertTrue(connexe)
        self.assertEqual(cout, 4.0)


if __name__ == "__main__":
    unittest.main()
