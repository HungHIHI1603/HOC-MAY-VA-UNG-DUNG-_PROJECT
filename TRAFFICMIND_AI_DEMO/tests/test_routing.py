import unittest, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app.routing import dijkstra, astar, haversine_km, quick_sort, rrt_plan, compare_route_algorithms

class RoutingTests(unittest.TestCase):
    def setUp(self):
        self.graph = {"A":[("B",2),("C",1)],"B":[("D",2)],"C":[("D",5)],"D":[]}
        self.coords = {"A":(10.0,106.0),"B":(10.01,106.0),"C":(10.0,106.01),"D":(10.02,106.0)}
    def test_dijkstra(self):
        path,cost=dijkstra(self.graph,"A","D")
        self.assertEqual(path,["A","B","D"]);self.assertEqual(cost,4)
    def test_astar(self):
        path,cost=astar(self.graph,self.coords,"A","D")
        self.assertEqual(path,["A","B","D"]);self.assertEqual(cost,4)
    def test_haversine(self):
        self.assertGreater(haversine_km((10,106),(10.01,106)),1)
    def test_quick_sort(self):
        self.assertEqual(quick_sort([5, 1, 4, 2, 3]), [1, 2, 3, 4, 5])
    def test_rrt_finds_path_without_obstacles(self):
        path = rrt_plan((0, 0), (5, 0), obstacles=[], seed=1)
        self.assertIsNotNone(path)
        self.assertEqual(path[0], (0, 0))
        self.assertEqual(path[-1], (5, 0))
    def test_dijkstra_astar_candidate_comparison(self):
        routes = [
            {"id": 0, "duration_min": 20, "geometry": {"coordinates": [[106,10],[106.01,10],[106.02,10]]}},
            {"id": 1, "duration_min": 15, "geometry": {"coordinates": [[106,10],[106.01,10.01],[106.02,10]]}},
        ]
        result = compare_route_algorithms(routes, (10,106), (10,106.02))
        self.assertEqual(result["dijkstra_route_id"], 1)
        self.assertEqual(result["astar_route_id"], 1)
if __name__=="__main__":unittest.main()
