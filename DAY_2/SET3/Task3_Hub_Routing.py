from collections import deque


def shortest_path(graph, start, goal):
    if start not in graph or goal not in graph:
        return None
    queue = deque([start])
    parent = {start: None}
    while queue:
        node = queue.popleft()
        if node == goal:
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            return path[::-1]
        for neighbor in graph.get(node, []):
            if neighbor not in parent:
                parent[neighbor] = node
                queue.append(neighbor)
    return None


def reachable_dfs(graph, start):
    if start not in graph:
        return []
    seen, order = set(), []

    def visit(node):
        seen.add(node)
        order.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in seen:
                visit(neighbor)

    visit(start)
    return order


def main():
    routes = {"NAG": ["MUM", "HYD", "DEL"],
              "MUM": ["NAG", "PUN", "AMD"],
              "PUN": ["MUM", "BLR"],
              "AMD": ["MUM", "DEL"],
              "DEL": ["NAG", "AMD", "JAI"],
              "JAI": ["DEL"],
              "HYD": ["NAG", "BLR"],
              "BLR": ["PUN", "HYD", "CHE"],
              "CHE": ["BLR"], "KOL": []}
    print("Adjacency list:")
    for hub, neighbors in routes.items():
        print(hub, "->", neighbors)
    path = shortest_path(routes, "JAI", "CHE")
    print("Fewest hops:", " -> ".join(path), "| Hops:", len(path) - 1)
    print("Unreachable:", shortest_path(routes, "NAG", "KOL"))
    visited = reachable_dfs(routes, "NAG")
    print("DFS from depot:", visited)
    print("Unreachable hubs:", sorted(set(routes) - set(visited)))
    print("Adjacency lists use O(V+E) space; BFS and DFS take O(V+E) time.")


if __name__ == "__main__":
    main()
