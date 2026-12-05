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


def safe_convert(state, button):
    ans = convert(state, button)
    if len(ans) > 4:
        return state
    return ans


def main():
    buttons = input().split()

    seen_states = set()
    unseen_states = {"0"}

    while unseen_states:
        state = unseen_states.pop()
        seen_states.add(state)
        new_states = set(safe_convert(state, button) for button in buttons)
        for new_state in new_states:
            if new_state not in seen_states:
                unseen_states.add(new_state)

    print(sum(map(int, seen_states)))


if __name__ == "__main__":
    main()
