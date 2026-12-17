from collections import deque


def build_graph(needs):
    graph = {name: [] for name in needs}
    for service, requirements in needs.items():
        for dependency in requirements:
            graph.setdefault(dependency, []).append(service)
    return graph


def order_bfs(needs):
    graph = build_graph(needs)
    degree = {node: 0 for node in graph}
    for neighbors in graph.values():
        for node in neighbors:
            degree[node] += 1
    queue = deque(node for node in graph if degree[node] == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            degree[neighbor] -= 1
            if degree[neighbor] == 0:
                queue.append(neighbor)
    return order if len(order) == len(graph) else None


def order_dfs(needs):
    graph = build_graph(needs)
    state, order, path = {}, [], []
    cycle = []

    def visit(node):
        state[node] = 1
        path.append(node)
        for neighbor in graph[node]:
            if state.get(neighbor) == 1:
                cycle.extend(path[path.index(neighbor):] + [neighbor])
                return False
            if neighbor not in state and not visit(neighbor):
                return False
        path.pop()
        state[node] = 2
        order.append(node)
        return True

    for node in graph:
        if node not in state and not visit(node):
            return None, cycle
    return order[::-1], []


def main():
    needs = {"database": [], "auth": ["database"], "inventory": ["database"],
             "pricing": ["inventory"], "cart": ["pricing", "auth"],
             "checkout": ["cart", "payment"], "payment": ["auth"],
             "gateway": ["checkout"]}
    print("Dependencies:", needs)
    print("BFS order:", order_bfs(needs))
    print("DFS order:", order_dfs(needs)[0])
    needs["database"] = ["gateway"]
    print("After adding circular dependency")
    print("BFS order:", order_bfs(needs))
    order, cycle = order_dfs(needs)
    print("DFS order:", order)
    print("Cycle:", " -> ".join(cycle))
    print("BFS/DFS: O(V+E) time, O(V) auxiliary space.")


if __name__ == "__main__":
    main()
