import sys

input = sys.stdin.readline


def convert(state, button):
    if button == "[oct]":
        return oct(int(state))[2:]
    elif button == "[bksp]":
        if len(state) == 1:
            return "0"
        return state[:-1]
    elif "*" in button:
        return str(int(state) * int(button[-2]))
    elif "/" in button:
        return str(int(state) // int(button[-2]))
    elif "->" in button:
        return state.replace(button[1], button[-2])
    else:
        if state == "0":
            return button[1]
        return state + button[1]


def main():
    buttons = input().split()

    reachable_state = [{"0"}] + [set() for i in range(3)]
    for depth in range(3):
        for button in buttons:
            reachable_state[depth + 1] |= set(convert(state, button) for state in reachable_state[depth])

    print(sum(map(int, reachable_state[-1])))


if __name__ == "__main__":
    main()
