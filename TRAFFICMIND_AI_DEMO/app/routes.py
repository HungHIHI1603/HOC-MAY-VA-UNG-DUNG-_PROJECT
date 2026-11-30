import math
import requests
from flask import Blueprint, jsonify, render_template, request
from .routing import haversine_km, quick_sort, rrt_plan, compare_route_algorithms

bp = Blueprint("main", __name__)
HEADERS = {"User-Agent": "TrafficMindAI-StudentDemo/1.0 (educational project)"}
OSRM = "https://router.project-osrm.org"
NOMINATIM = "https://nominatim.openstreetmap.org/search"

@bp.get("/")
def index():
    return render_template("index.html")

@bp.get("/api/geocode")
def geocode():
    q = (request.args.get("q") or "").strip()
    if len(q) < 2:
        return jsonify(error="Vui lòng nhập địa điểm cụ thể."), 400
    try:
        r = requests.get(NOMINATIM, params={"q": q, "format": "jsonv2", "limit": 5}, headers=HEADERS, timeout=15)
        r.raise_for_status()
        rows = r.json()
        return jsonify([{"name": x.get("display_name"), "lat": float(x["lat"]), "lon": float(x["lon"])} for x in rows])
    except requests.RequestException as exc:
        return jsonify(error=f"Không kết nối được dịch vụ tìm địa điểm: {exc}"), 502
    except (ValueError, KeyError):
        return jsonify(error="Dữ liệu địa điểm trả về không hợp lệ."), 502

@bp.post("/api/route")
def route():
    data = request.get_json(silent=True) or {}
    try:
        start = data["start"]
        end = data["end"]
        coords = [(float(start["lon"]), float(start["lat"])), (float(end["lon"]), float(end["lat"]))]
    except (KeyError, TypeError, ValueError):
        return jsonify(error="Thiếu hoặc sai tọa độ điểm đi/đến."), 400
    if not all(math.isfinite(lon) and math.isfinite(lat) and -180 <= lon <= 180 and -90 <= lat <= 90 for lon, lat in coords):
        return jsonify(error="Tọa độ không hợp lệ."), 400
    vehicle = data.get("profile", "motorbike")
    # OSRM demo endpoint supports road routing only. Train is intentionally not
    # faked as a road route; railway routing needs a rail-specific data provider.
    if vehicle == "train":
        return jsonify(error="Tuyến tàu hỏa chưa được hỗ trợ bởi máy chủ OSRM đường bộ. Cần tích hợp nguồn dữ liệu đường sắt riêng."), 501
    profile = "driving" if vehicle in ("motorbike", "car", "bus") else "driving"
    url = f"{OSRM}/route/v1/{profile}/{coords[0][0]},{coords[0][1]};{coords[1][0]},{coords[1][1]}"
    try:
        r = requests.get(url, params={"alternatives": "3", "overview": "full", "geometries": "geojson", "steps": "false"}, timeout=25)
        r.raise_for_status()
        payload = r.json()
        if payload.get("code") != "Ok" or not payload.get("routes"):
            return jsonify(error="Không tìm thấy tuyến đường. Hãy thử địa điểm khác."), 404
        routes = []
        for i, item in enumerate(payload["routes"]):
            routes.append({
                "id": i,
                "distance_km": round(item["distance"] / 1000, 2),
                "duration_min": round(item["duration"] / 60, 1),
                "geometry": item["geometry"],
            })
        return jsonify(routes=routes, message="Đã lấy tuyến từ OSRM.")
    except requests.RequestException as exc:
        return jsonify(error=f"Không kết nối được dịch vụ định tuyến: {exc}"), 502

@bp.post("/api/evaluate")
def evaluate():
    data = request.get_json(silent=True) or {}
    routes = data.get("routes") or []
    incidents = data.get("incidents") or []
    if not routes:
        return jsonify(error="Chưa có tuyến đường để đánh giá."), 400
    results = []
    for route in routes:
        coords = (route.get("geometry") or {}).get("coordinates") or []
        base = float(route.get("duration_min", 0))
        penalty = 0.0
        affected = []
        for inc in incidents:
            try:
                point = (float(inc["lat"]), float(inc["lon"]))
                radius = max(0.1, min(5.0, float(inc.get("radius_km", 0.5))))
                nearest = min((haversine_km((p[1], p[0]), point) for p in coords[::max(1, len(coords)//250)]), default=999)
                if nearest <= radius:
                    severity = max(1, min(3, int(inc.get("severity", 2))))
                    kind = inc.get("type", "traffic")
                    # Delay model is an explicit simulation rule, not live traffic.
                    factor = {"traffic": 4.0, "accident": 7.0, "construction": 5.0}.get(kind, 4.0)
                    delay = factor * severity * max(0.25, 1 - nearest / radius)
                    penalty += delay
                    affected.append({"id": inc.get("id"), "type": kind, "delay_min": round(delay, 1)})
            except (KeyError, TypeError, ValueError):
                continue
        results.append({
            "id": route.get("id"),
            "base_min": round(base, 1),
            "delay_min": round(penalty, 1),
            "effective_min": round(base + penalty, 1),
            "affected": affected,
            "distance_km": route.get("distance_km"),
            "geometry": route.get("geometry"),
        })
    results = quick_sort(results, key=lambda x: x["effective_min"])
    return jsonify(ranked=results, selected_id=results[0]["id"])


def _route_score(route, incidents):
    coords = (route.get("geometry") or {}).get("coordinates") or []
    base = float(route.get("duration_min", 0))
    penalty, affected = 0.0, []
    for inc in incidents:
        try:
            point = (float(inc["lat"]), float(inc["lon"]))
            radius = max(0.1, min(5.0, float(inc.get("radius_km", 0.5))))
            sample = coords[::max(1, len(coords)//400)]
            nearest = min((haversine_km((pt[1], pt[0]), point) for pt in sample), default=999)
            if nearest <= radius:
                severity = max(1, min(3, int(inc.get("severity", 2))))
                kind = inc.get("type", "traffic")
                factor = {"traffic": 4.0, "accident": 7.0, "construction": 5.0}.get(kind, 4.0)
                delay = factor * severity * max(0.25, 1 - nearest / radius)
                penalty += delay
                affected.append({"id": inc.get("id"), "type": kind, "delay_min": round(delay, 1)})
        except (KeyError, TypeError, ValueError):
            continue
    return {
        "id": route.get("id"),
        "base_min": round(base, 1),
        "delay_min": round(penalty, 1),
        "effective_min": round(base + penalty, 1),
        "affected": affected,
        "distance_km": route.get("distance_km"),
        "geometry": route.get("geometry"),
    }

@bp.post("/api/reroute")
def reroute():
    """Generate real road detour candidates by routing through points around each incident."""
    data = request.get_json(silent=True) or {}
    try:
        start, end = data["start"], data["end"]
        a = (float(start["lon"]), float(start["lat"]))
        b = (float(end["lon"]), float(end["lat"]))
        incidents = data.get("incidents") or []
        vehicle = data.get("profile", "motorbike")
    except (KeyError, TypeError, ValueError):
        return jsonify(error="Thiếu điểm A/B hoặc tọa độ không hợp lệ."), 400
    if vehicle == "train":
        return jsonify(error="Tàu hỏa cần nguồn định tuyến đường sắt riêng."), 501
    if not all(math.isfinite(x) for x in (*a, *b)) or not (-180 <= a[0] <= 180 and -180 <= b[0] <= 180 and -90 <= a[1] <= 90 and -90 <= b[1] <= 90):
        return jsonify(error="Tọa độ A/B không hợp lệ."), 400

    candidates, seen = [], set()
    def fetch(coords, alternatives=False):
        coord_text = ";".join(f"{x},{y}" for x, y in coords)
        url = f"{OSRM}/route/v1/driving/{coord_text}"
        resp = requests.get(url, params={"alternatives": "3" if alternatives else "false", "overview": "full", "geometries": "geojson", "steps": "false"}, timeout=25)
        resp.raise_for_status()
        payload = resp.json()
        if payload.get("code") != "Ok":
            return
        for item in payload.get("routes", []):
            geometry = item.get("geometry") or {}
            key = tuple((round(pt[0], 4), round(pt[1], 4)) for pt in geometry.get("coordinates", [])[::max(1, len(geometry.get("coordinates", []))//50)])
            if not key or key in seen:
                continue
            seen.add(key)
            candidates.append({
                "id": len(candidates),
                "distance_km": round(item["distance"]/1000, 2),
                "duration_min": round(item["duration"]/60, 1),
                "geometry": geometry
            })
    try:
        fetch([a, b], alternatives=True)

        # RRT searches a collision-free path in a local kilometre coordinate
        # system. Its selected waypoints are then snapped/routed along real roads
        # by OSRM (RRT itself is not treated as a road network).
        if incidents:
            lat0 = (a[1] + b[1]) / 2.0
            km_per_lon = max(20.0, 111.0 * math.cos(math.radians(lat0)))
            def to_xy(lon, lat):
                return ((lon - a[0]) * km_per_lon, (lat - a[1]) * 111.0)
            def to_lonlat(x, y):
                return (a[0] + x / km_per_lon, a[1] + y / 111.0)
            obstacles = []
            for inc in incidents[:12]:
                try:
                    ox, oy = to_xy(float(inc["lon"]), float(inc["lat"]))
                    rad = max(0.15, min(5.0, float(inc.get("radius_km", .5)))) + .2
                    obstacles.append((ox, oy, rad))
                except (KeyError, TypeError, ValueError):
                    continue
            rrt_path = rrt_plan(to_xy(*a), to_xy(*b), obstacles=obstacles,
                                step_size=1.0, max_iterations=7000, seed=19)
            if rrt_path and len(rrt_path) > 2:
                # Keep a few RRT bends as via-points; OSRM calculates road geometry.
                inner = rrt_path[1:-1]
                count = min(3, len(inner))
                chosen = [inner[round(i * (len(inner)-1) / max(1, count-1))]
                          for i in range(count)] if count else []
                via = [to_lonlat(x, y) for x, y in chosen]
                try:
                    fetch([a, *via, b], alternatives=False)
                except requests.RequestException:
                    pass

        # A waypoint is placed outside the incident radius. Each side is tested
        # independently; OSRM then calculates actual road segments via that point.
        for inc in incidents[:6]:
            try:
                lat, lon = float(inc["lat"]), float(inc["lon"])
                radius = max(0.2, min(5.0, float(inc.get("radius_km", .5))))
            except (KeyError, TypeError, ValueError):
                continue
            offset = radius + 0.45
            lat_delta = offset / 111.0
            lon_delta = offset / max(20.0, 111.0 * math.cos(math.radians(lat)))
            for dx, dy in ((lon_delta,0),(-lon_delta,0),(0,lat_delta),(0,-lat_delta)):
                wp = (max(-180,min(180,lon+dx)), max(-85,min(85,lat+dy)))
                fetch([a, wp, b], alternatives=False)
        if not candidates:
            return jsonify(error="Không tìm được tuyến phù hợp. Hãy thử điểm A/B khác."), 404
        ranked = [_route_score(route, incidents) for route in candidates]
        ranked = quick_sort(ranked, key=lambda x: (x["effective_min"], x["delay_min"], x["distance_km"] or 0))
        # Dijkstra and A* independently select a candidate on the candidate-route graph.
        algo_comparison = compare_route_algorithms(ranked, (a[1], a[0]), (b[1], b[0]))
        return jsonify(ranked=ranked, selected_id=ranked[0]["id"], candidates=len(ranked),
                       algorithm_comparison=algo_comparison,
                       message="Quick Sort xếp hạng tuyến; Dijkstra và A* so sánh tuyến ứng viên; RRT đề xuất waypoint để OSRM tính đường thực tế.")
    except requests.RequestException as exc:
        return jsonify(error=f"Không kết nối được máy chủ định tuyến OSRM: {exc}"), 502
