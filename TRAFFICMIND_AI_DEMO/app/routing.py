"""Small, dependency-free graph algorithms used for demonstration/testing."""
import heapq
import math

def haversine_km(a, b):
    lat1, lon1 = a
    lat2, lon2 = b
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2-lat1)
    dl = math.radians(lon2-lon1)
    h = math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return 2*r*math.asin(min(1, math.sqrt(h)))

def dijkstra(graph, start, goal):
    """graph: {node: [(neighbor, nonnegative_cost), ...]}"""
    if start not in graph or goal not in graph:
        return None, float("inf")
    queue = [(0.0, start)]
    dist, prev = {start: 0.0}, {}
    while queue:
        cost, node = heapq.heappop(queue)
        if cost != dist.get(node):
            continue
        if node == goal:
            path = [goal]
            while path[-1] != start:
                path.append(prev[path[-1]])
            return list(reversed(path)), cost
        for nxt, weight in graph.get(node, []):
            if weight < 0:
                continue
            candidate = cost + weight
            if candidate < dist.get(nxt, float("inf")):
                dist[nxt], prev[nxt] = candidate, node
                heapq.heappush(queue, (candidate, nxt))
    return None, float("inf")

def astar(graph, coordinates, start, goal, max_speed_kmh=130.0):
    """A* with admissible straight-line-time heuristic when edge costs are minutes."""
    if start not in graph or goal not in graph:
        return None, float("inf")
    def heuristic(node):
        if node not in coordinates or goal not in coordinates:
            return 0.0
        return haversine_km(coordinates[node], coordinates[goal]) / max(max_speed_kmh, 1) * 60
    queue = [(heuristic(start), 0.0, start)]
    g, prev = {start: 0.0}, {}
    while queue:
        _, cost, node = heapq.heappop(queue)
        if cost != g.get(node):
            continue
        if node == goal:
            path = [goal]
            while path[-1] != start:
                path.append(prev[path[-1]])
            return list(reversed(path)), cost
        for nxt, weight in graph.get(node, []):
            if weight < 0:
                continue
            candidate = cost + weight
            if candidate < g.get(nxt, float("inf")):
                g[nxt], prev[nxt] = candidate, node
                heapq.heappush(queue, (candidate + heuristic(nxt), candidate, nxt))
    return None, float("inf")


def quick_sort(items, key=lambda item: item):
    """Return a sorted copy using Quick Sort (ascending by key)."""
    values = list(items)
    def partition(low, high):
        pivot = key(values[high])
        i = low - 1
        for j in range(low, high):
            if key(values[j]) <= pivot:
                i += 1
                values[i], values[j] = values[j], values[i]
        values[i + 1], values[high] = values[high], values[i + 1]
        return i + 1
    def sort(low, high):
        if low < high:
            pivot_index = partition(low, high)
            sort(low, pivot_index - 1)
            sort(pivot_index + 1, high)
    if values:
        sort(0, len(values) - 1)
    return values


def _segment_hits_circle(a, b, center, radius):
    """Check whether segment AB intersects a circular obstacle."""
    ax, ay = a
    bx, by = b
    cx, cy = center
    dx, dy = bx - ax, by - ay
    length2 = dx * dx + dy * dy
    if length2 == 0:
        return math.hypot(ax - cx, ay - cy) < radius
    t = max(0.0, min(1.0, ((cx - ax) * dx + (cy - ay) * dy) / length2))
    px, py = ax + t * dx, ay + t * dy
    return math.hypot(px - cx, py - cy) < radius


def rrt_plan(start, goal, obstacles=None, step_size=1.0, max_iterations=5000,
             bounds=None, seed=7):
    """
    Basic 2D Rapidly-exploring Random Tree planner.
    Coordinates are arbitrary planar units (use km in a local map projection).
    obstacles: [(x, y, radius), ...].
    Returns a collision-free waypoint path, or None if no path is found.
    """
    import random
    obstacles = obstacles or []
    rng = random.Random(seed)
    sx, sy = start
    gx, gy = goal
    if bounds is None:
        pad = max(2.0, math.hypot(gx - sx, gy - sy) * 0.25)
        bounds = (min(sx, gx) - pad, min(sy, gy) - pad,
                  max(sx, gx) + pad, max(sy, gy) + pad)
    xmin, ymin, xmax, ymax = bounds

    def point_free(point):
        return all(math.hypot(point[0] - ox, point[1] - oy) >= radius
                   for ox, oy, radius in obstacles)

    def edge_free(a, b):
        return all(not _segment_hits_circle(a, b, (ox, oy), radius)
                   for ox, oy, radius in obstacles)

    if not point_free(start) or not point_free(goal):
        return None
    nodes = [start]
    parents = [-1]
    for _ in range(max_iterations):
        sample = goal if rng.random() < 0.15 else (
            rng.uniform(xmin, xmax), rng.uniform(ymin, ymax))
        nearest_i = min(range(len(nodes)),
                        key=lambda i: math.dist(nodes[i], sample))
        nearest = nodes[nearest_i]
        dx, dy = sample[0] - nearest[0], sample[1] - nearest[1]
        distance = math.hypot(dx, dy)
        if distance == 0:
            continue
        scale = min(step_size, distance) / distance
        new = (nearest[0] + dx * scale, nearest[1] + dy * scale)
        if not point_free(new) or not edge_free(nearest, new):
            continue
        nodes.append(new)
        parents.append(nearest_i)
        new_i = len(nodes) - 1
        if math.dist(new, goal) <= step_size and edge_free(new, goal):
            nodes.append(goal)
            parents.append(new_i)
            path = []
            cursor = len(nodes) - 1
            while cursor != -1:
                path.append(nodes[cursor])
                cursor = parents[cursor]
            return list(reversed(path))
    return None


def compare_route_algorithms(routes, start_latlon, goal_latlon):
    """
    Run Dijkstra and A* over a candidate-route graph.
    Each candidate is represented as S -> candidate midpoint -> G,
    with OSRM travel time split across the two edges.
    Returns the selected candidate IDs for both algorithms.
    """
    graph = {"S": []}
    coordinates = {"S": start_latlon, "G": goal_latlon}
    graph["G"] = []
    route_nodes = {}
    for route in routes:
        rid = route.get("id")
        node = f"R{rid}"
        route_nodes[node] = rid
        graph[node] = []
        graph["S"].append((node, float(route.get("duration_min", route.get("base_min", 0))) / 2))
        graph[node].append(("G", float(route.get("duration_min", route.get("base_min", 0))) / 2))
        coords = (route.get("geometry") or {}).get("coordinates") or []
        if coords:
            mid = coords[len(coords)//2]
            coordinates[node] = (mid[1], mid[0])
    d_path, d_cost = dijkstra(graph, "S", "G")
    a_path, a_cost = astar(graph, coordinates, "S", "G")
    def route_id(path):
        if not path:
            return None
        return next((route_nodes[node] for node in path if node in route_nodes), None)
    return {
        "dijkstra_route_id": route_id(d_path),
        "dijkstra_cost_min": round(d_cost, 2) if math.isfinite(d_cost) else None,
        "astar_route_id": route_id(a_path),
        "astar_cost_min": round(a_cost, 2) if math.isfinite(a_cost) else None,
    }
