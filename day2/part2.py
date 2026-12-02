import sys

input = sys.stdin.readline


def main():
    order = {color: i for i, color in enumerate("roygbv")}
    instructions = sorted(input().strip(), key=lambda x: (-order[x]) % 6)

    starting_pos = "r"
    d = lambda start, end: ((order[end] - order[start] + 5) % 6) + 1
    ans = d(starting_pos, instructions[0])

    for i in range(1, len(instructions)):
        ans += d(instructions[i - 1], instructions[i])

    print(ans)


if __name__ == "__main__":
    main()
