import heapq

def dijkstra(adj, source, target):
    """
    adj : adjacency list (dict)
          { 'CityA': [('CityB', distance), ('CityC', distance), ...], ... }

    source : starting city (string)
    target : destination city (string)

    Returns:
      path (list of cities) and total_distance (float)
    """

    # Initialize distance and predecessor maps
    INF = float('inf')
    dist = {city: INF for city in adj}
    prev = {city: None for city in adj}

    dist[source] = 0

    # Priority queue: (distance_so_far, city)
    pq = [(0, source)]

    while pq:
        current_dist, city = heapq.heappop(pq)

        # If we reach the target, stop early (optimization)
        if city == target:
            break

        # Skip outdated entries
        if current_dist > dist[city]:
            continue

        # Explore neighbors
        for neighbor, weight in adj[city]:
            new_dist = current_dist + weight

            # Relaxation step: found a better path
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                prev[neighbor] = city
                heapq.heappush(pq, (new_dist, neighbor))

    # If the target is unreachable
    if dist[target] == INF:
        return [], float('inf')

    # Reconstruct path (backtracking from target → source)
    path = []
    current = target
    while current is not None:
        path.append(current)
        current = prev[current]

    path.reverse()  # Reverse to get source → target

    return path, dist[target]
