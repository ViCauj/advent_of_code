import sys
from collections import Counter

input = sys.stdin.readlines


def main():
    L = list(map(lambda x: int(x.strip()), input()))
    count = Counter(L)
    sorted_count = sorted(count.items(), key=lambda x: x[1], reverse=True)
    # print(sorted_count[:10])

    ans = 1
    for n, _ in sorted_count[:3]:
        ans *= n
    print(ans)


if __name__ == "__main__":
    main()
