import sys

input = sys.stdin.readlines


def main():
    forest = list(map(lambda x: [i for i in range(len(x)) if x[i] == "#"], input()))
    n = len(forest)

    ans = 0
    for i in range(len(forest)):
        for j in forest[i]:
            for di in range(min(j + 1, n - i)):
                for j2 in forest[i + di]:
                    dj = j2 - j
                    if (dj > 0) and (i + dj + di < n) and (j - di in forest[i + dj]) and (j + dj - di in forest[i + dj + di]):
                        ans += 1

    print(ans)


if __name__ == "__main__":
    main()
