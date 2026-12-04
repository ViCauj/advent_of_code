import sys
from collections import defaultdict

input = sys.stdin.readlines


def main():
    barcode = "".join(map(lambda x: x.strip(), input()))

    simplified_barcode = defaultdict(list)
    for i, color in enumerate(barcode):
        if color != "?":
            simplified_barcode[color].append(i)

    for n_instruction in range(max(1, len(simplified_barcode)), len(barcode) + 1):
        valid = True
        reserved_idx = set()
        for idxs in simplified_barcode.values():
            idx_to_reserve = set(map(lambda idx: idx % n_instruction, idxs))
            if reserved_idx.isdisjoint(idx_to_reserve):
                reserved_idx |= idx_to_reserve
            else:
                valid = False
                break
        if valid:
            print(n_instruction)
            break


if __name__ == "__main__":
    main()
