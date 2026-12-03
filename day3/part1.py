import sys

input = sys.stdin.readlines


def main():
    forest = list(map(lambda x: [i for i in range(len(x)) if x[i] == "#"], input()))

    ans = 0
    for i, js in enumerate(forest):
        for idx_j1 in range(len(js) - 1):
            for idx_j2 in range(idx_j1 + 1, len(js)):
                j1, j2 = js[idx_j1], js[idx_j2]
                c = j2 - j1
                if (i + c < len(forest)) and (j1 in forest[i + c]) and (j2 in forest[i + c]):
                    ans += 1

    print(ans)


if __name__ == "__main__":
    main()
