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


def detect_cycle(graph):
    state, path = {}, []

    def visit(node):
        state[node] = 1
        path.append(node)
        for neighbor in graph.get(node, []):
            if state.get(neighbor) == 1:
                return path[path.index(neighbor):] + [neighbor]
            if neighbor not in state:
                cycle = visit(neighbor)
                if cycle:
                    return cycle
        path.pop()
        state[node] = 2
        return None

    for node in graph:
        if node not in state:
            cycle = visit(node)
            if cycle:
                return cycle
    return None


def main():
    graph = {"registration": ["assessment"],
             "assessment": ["surveyor", "settlement"],
             "surveyor": ["assessment", "settlement"],
             "settlement": []}
    path = shortest_path(graph, "registration", "settlement")
    print("Graph:", graph)
    print("Shortest path:", path, "| Steps:", len(path) - 1)
    print("Unreachable:", shortest_path(graph, "surveyor", "registration"))
    print("Loop:", detect_cycle(graph))
    graph["surveyor"] = ["settlement"]
    print("Corrected workflow loop:", detect_cycle(graph))
    print("Empty graph:", shortest_path({}, "A", "B"), detect_cycle({}))
    print("Self loop:", detect_cycle({"A": ["A"]}))
    print("BFS/DFS O(V+E) time; O(V) auxiliary space.")


if __name__ == "__main__":
    main()
