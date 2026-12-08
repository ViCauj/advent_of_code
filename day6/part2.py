import sys
import numpy as np

input = sys.stdin.readlines


def display(matrix):
    for row in matrix:
        print("  ".join(f"{str(val):>{len(matrix)}}" for i, val in enumerate(row)))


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

    N = len(edge) // 4
    unfolded_light = np.empty((N + 1, N + 1), dtype=int)

    unfolded_light[0, 0] = next(iter(corner))
    for i in range(1, 2 * N + 1):
        if i == 1:
            neighbour = iter(adj[unfolded_light[0, 0]])
            unfolded_light[0, 1] = next(neighbour)
            unfolded_light[1, 0] = next(neighbour)
        else:
            for k in range(i // 2, max(i - N - 1, 0), -1):
                unfolded_light[k, i - k] = next(iter(adj[unfolded_light[k - 1, i - k]] & adj[unfolded_light[k, i - k - 1]] - {unfolded_light[k - 1, i - k - 1]}))
                unfolded_light[i - k, k] = next(iter(adj[unfolded_light[i - k - 1, k]] & adj[unfolded_light[i - k, k - 1]] - {unfolded_light[i - k - 1, k - 1]}))
            if i <= N:
                unfolded_light[i, 0] = next(iter(adj[unfolded_light[i - 1, 0]] - {unfolded_light[i - 1, 1]} - {unfolded_light[i - 2, 0]}))
                unfolded_light[0, i] = next(iter(adj[unfolded_light[0, i - 1]] - {unfolded_light[1, i - 1]} - {unfolded_light[0, i - 2]}))

    obj = {1: np.array([47, 30]), 2: np.array([29, 59]), 3: np.array([56, 35])}
    dt12 = obj[2] - obj[1]
    dt13 = obj[3] - obj[1]

    for _ in range(4):
        for mat in (unfolded_light, unfolded_light.T):
            raw = [np.argwhere(mat == i + 1)[0].astype(float) for i in range(3)]
            dg12 = raw[1] - raw[0]
            dg13 = raw[2] - raw[0]

            ratios = []
            for dg, dt in ((dg12, dt12), (dg13, dt13)):
                for k in range(2):
                    if dg[k] != 0:
                        ratios.append(dt[k] / dg[k])

            if ratios and all(np.isclose(r, ratios[0], atol=1e-6) for r in ratios):
                d = ratios[0]
                origin = obj[1] - d * raw[0]
                raw_2026 = np.argwhere(mat == 2026)[0].astype(float)
                ans = np.round(origin + d * raw_2026).astype(int)
                print(f"{ans[0]},{ans[1]}")
                return
        unfolded_light = np.rot90(unfolded_light)


if __name__ == "__main__":
    main()
