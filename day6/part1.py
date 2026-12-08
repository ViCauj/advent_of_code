import sys

input = sys.stdin.readlines


def main():
    adj = {}
    instruction_manual = list(map(lambda x: x.strip(), input()))

    for instructions in instruction_manual:
        wires = list(map(int, instructions.replace(",", "-").split("-")))
        a, b = wires[0], set(wires[1:])

        adj[a] = adj.get(a, set()) | b
        for wire in b:
            adj[wire] = adj.get(wire, set()) | {a}

    corner, edge, inside = set(), set(), set()
    for key, value in adj.items():
        if len(value) == 2:
            corner.add(key)
            edge.add(key)
        elif len(value) == 3:
            edge.add(key)
        else:
            inside.add(key)

    cur_node = next(iter(corner))
    visited = {cur_node}
    for _ in range(len(edge) // 8):
        cur_node = next(iter(adj[cur_node] & edge - visited))
        visited.add(cur_node)

    border_neighbors = adj[cur_node] & edge
    prev_node = None
    for _ in range(len(edge) // 8):
        candidates = adj[cur_node] - visited - edge
        if prev_node is None:
            nxt = next(n for n in candidates if not (adj[n] & border_neighbors))
        else:
            nxt = next(n for n in candidates if (adj[n] & adj[prev_node]) == {cur_node})

        prev_node = cur_node
        cur_node = nxt
        visited.add(cur_node)

    print(cur_node)


if __name__ == "__main__":
    main()
