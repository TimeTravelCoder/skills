#!/usr/bin/env python3
"""Emit checked gate/adder truth tables or minimize a small SOP by enumeration."""

import argparse
from functools import lru_cache
from itertools import product


GATES = {
    "NOT": lambda a: 1 - a,
    "AND": lambda a, b: a & b,
    "OR": lambda a, b: a | b,
    "XOR": lambda a, b: a ^ b,
    "NAND": lambda a, b: 1 - (a & b),
    "NOR": lambda a, b: 1 - (a | b),
    "XNOR": lambda a, b: 1 - (a ^ b),
}


def full_adder(a, b, cin):
    propagate = a ^ b
    return propagate ^ cin, (a & b) | (propagate & cin)


def markdown_table(headers, rows):
    for row in (headers, ["---"] * len(headers), *rows):
        print("| " + " | ".join(map(str, row)) + " |")


def gray_labels(width):
    if width == 0:
        return [""]
    return [format(i ^ (i >> 1), f"0{width}b") for i in range(2 ** width)]


def cube_cells(pattern):
    possibilities = [(0, 1) if bit == "-" else (int(bit),) for bit in pattern]
    return frozenset(int("".join(map(str, bits)), 2) for bits in product(*possibilities))


def minimum_sop(width, ones, dc):
    """Return terms with '-' in positions that do not constrain the input."""
    if not 1 <= width <= 4:
        raise ValueError("SOP 只接受 1 至 4 个变量")
    if ones & dc or any(i < 0 or i >= 2 ** width for i in ones | dc):
        raise ValueError("最小项必须在范围内，ones 与 dc 不能重叠")
    allowed = ones | dc
    cubes = []
    for symbols in product("01-", repeat=width):
        pattern = "".join(symbols)
        cells = cube_cells(pattern)
        if cells <= allowed and cells & ones:
            cubes.append((pattern, cells & ones))

    def cost(terms):
        return len(terms), sum(len(t) - t.count("-") for t in terms), terms

    @lru_cache(maxsize=None)
    def cover(remaining):
        if not remaining:
            return ()
        pivot = min(remaining)
        options = (
            tuple(sorted((p, *cover(remaining - cells))))
            for p, cells in cubes if pivot in cells
        )
        return min(options, key=cost)

    return cover(frozenset(ones))


def render_kmap(names, ones, dc):
    terms = minimum_sop(len(names), ones, dc)
    split = len(names) // 2
    left, top = names[:split], names[split:]
    rows = []
    for r in gray_labels(len(left)):
        cells = []
        for c in gray_labels(len(top)):
            index = int(r + c, 2)
            value = "1" if index in ones else "X" if index in dc else "0"
            cells.append(f"{value} · m{index}")
        rows.append([r or "—", *cells])
    markdown_table([f"{left or '—'} ＼ {top}", *gray_labels(len(top))], rows)
    pieces = []
    for term in terms:
        text = "".join(v + ("′" if b == "0" else "") for v, b in zip(names, term) if b != "-")
        pieces.append(text or "1")
    print("\n最小 SOP F = " + (" + ".join(pieces) or "0"))
    for label, term in zip(pieces, terms):
        indices = ", ".join(f"m{i}" for i in sorted(cube_cells(term)))
        print(f"- {label} 覆盖 {indices}")


def index_set(value):
    if not value:
        return set()
    try:
        items = [int(item) for item in value.split(",")]
    except ValueError as exc:
        raise argparse.ArgumentTypeError("请给出逗号分隔的十进制最小项编号") from exc
    if len(items) != len(set(items)):
        raise argparse.ArgumentTypeError("最小项编号不能重复")
    return set(items)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="task", required=True)
    gate = sub.add_parser("gate")
    gate.add_argument("kind", type=str.upper, choices=GATES)
    sub.add_parser("adder")
    kmap = sub.add_parser("kmap")
    kmap.add_argument("--vars", required=True, help="按最高位至最低位，如 ABCD")
    kmap.add_argument("--ones", type=index_set, default=set())
    kmap.add_argument("--dc", type=index_set, default=set())
    args = parser.parse_args()

    if args.task == "gate":
        names = ("A",) if args.kind == "NOT" else ("A", "B")
        f = GATES[args.kind]
        rows = [(*bits, f(*bits)) for bits in product((0, 1), repeat=len(names))]
        markdown_table((*names, "Y"), rows)
    elif args.task == "adder":
        rows = [(*bits, *full_adder(*bits)) for bits in product((0, 1), repeat=3)]
        markdown_table(("A", "B", "Cin", "S", "Cout"), rows)
    else:
        names = args.vars
        if not 1 <= len(names) <= 4 or len(set(names)) != len(names) or any(c not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" for c in names):
            parser.error("--vars 需要 1 至 4 个不重复的大写英文字母")
        try:
            render_kmap(names, args.ones, args.dc)
        except ValueError as exc:
            parser.error(str(exc))


if __name__ == "__main__":
    main()
