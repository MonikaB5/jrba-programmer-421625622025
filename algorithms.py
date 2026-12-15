import heapq


def binary_search(items, target):
    low = 0
    high = len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def merge_sort(items, key=None):
    if key is None:
        key = lambda value: value
    if len(items) <= 1:
        return list(items)
    middle = len(items) // 2
    left = merge_sort(items[:middle], key)
    right = merge_sort(items[middle:], key)
    return _merge(left, right, key)


def _merge(left, right, key):
    merged = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        if key(left[left_index]) <= key(right[right_index]):
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    while left_index < len(left):
        merged.append(left[left_index])
        left_index += 1
    while right_index < len(right):
        merged.append(right[right_index])
        right_index += 1
    return merged


def find_duplicates(items):
    seen = set()
    repeated = set()
    duplicates = []
    for item in items:
        if item in seen:
            if item not in repeated:
                duplicates.append(item)
                repeated.add(item)
        else:
            seen.add(item)
    return duplicates


def _default_weight(parcel):
    if isinstance(parcel, dict):
        if "weight_kg" in parcel:
            return parcel["weight_kg"]
        return parcel.get("weight", 0)
    return getattr(parcel, "weight_kg", getattr(parcel, "weight", 0))


def top_k_heaviest(parcels, k, key=None):
    if k <= 0:
        return []
    if key is None:
        key = _default_weight
    return heapq.nlargest(k, parcels, key=key)


def build_graph(roads):
    graph = {}
    for road in roads:
        if isinstance(road, dict):
            source = road["from"].strip()
            destination = road["to"].strip()
            distance = road.get("km", road.get("distance_km"))
        else:
            source, destination, distance = road
            source = source.strip()
            destination = destination.strip()
        distance = float(distance)
        if distance < 0:
            raise ValueError("Road distance cannot be negative")
        graph.setdefault(source, []).append((destination, distance))
        graph.setdefault(destination, []).append((source, distance))
    return graph


def shortest_route(graph, start, end):
    start = start.strip()
    end = end.strip()
    distances = {start: 0}
    previous = {}
    visited = set()
    heap = [(0, start)]
    while heap:
        current_distance, town = heapq.heappop(heap)
        if town in visited:
            continue
        visited.add(town)
        if town == end:
            break
        for neighbour, road_distance in graph.get(town, []):
            candidate = current_distance + road_distance
            if candidate < distances.get(neighbour, float("inf")):
                distances[neighbour] = candidate
                previous[neighbour] = town
                heapq.heappush(heap, (candidate, neighbour))
    if end not in distances:
        return None
    path = []
    town = end
    while town != start:
        path.append(town)
        if town not in previous:
            return None
        town = previous[town]
    path.append(start)
    path.reverse()
    total = distances[end]
    if total == int(total):
        total = int(total)
    return path, total
