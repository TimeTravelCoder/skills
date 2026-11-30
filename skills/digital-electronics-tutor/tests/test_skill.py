from decimal import Decimal as D
from itertools import product
from pathlib import Path
import re
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import logic_table as logic
import timing_check as timing


def asset(relative):
    path = ROOT / relative
    return path if path.is_file() else path.with_name(path.name + ".txt")


def cli(script, *args):
    return subprocess.run([sys.executable, str(ROOT / "scripts" / script), *args],
                          cwd=ROOT, capture_output=True, text=True)


class LogicTests(unittest.TestCase):
    def test_gate_outputs(self):
        expected = {"AND": "0001", "OR": "0111", "XOR": "0110",
                    "NAND": "1110", "NOR": "1000", "XNOR": "1001"}
        for gate, bits in expected.items():
            actual = "".join(str(logic.GATES[gate](*row)) for row in product((0, 1), repeat=2))
            self.assertEqual(actual, bits, gate)
        self.assertEqual([logic.GATES["NOT"](i) for i in (0, 1)], [1, 0])

    def test_full_adder_against_integer_arithmetic(self):
        for bits in product((0, 1), repeat=3):
            s, cout = logic.full_adder(*bits)
            self.assertEqual(2 * cout + s, sum(bits), bits)

    def test_wraparound_and_dc(self):
        terms = logic.minimum_sop(4, {0, 2, 8}, {10})
        self.assertEqual(terms, ("-0-0",))
        self.assertEqual(logic.cube_cells(terms[0]), {0, 2, 8, 10})

    def test_all_three_variable_functions(self):
        # Enumerate legal implicants independently as bitmasks; check optimum.
        all_rows = range(8)
        cubes = []
        for const_mask in all_rows:
            for fixed in all_rows:
                if fixed & ~const_mask:
                    continue
                cells = sum(1 << row for row in all_rows if row & const_mask == fixed)
                cubes.append((cells, bin(const_mask).count("1")))

        for on in range(256):
            ones = {row for row in all_rows if on & (1 << row)}
            actual = logic.minimum_sop(3, ones, set())
            actual_cells = set().union(*(logic.cube_cells(p) for p in actual))
            self.assertEqual(actual_cells, ones)
            best = {0: (0, 0)}
            for cells, literals in cubes:
                if cells & ~on:
                    continue
                for prior, (items, prior_literals) in list(best.items()):
                    union = prior | cells
                    cost = (items + 1, prior_literals + literals)
                    best[union] = min(best.get(union, cost), cost)
            self.assertEqual((len(actual), sum(3 - p.count("-") for p in actual)), best[on])

    def test_constants_and_gray_adjacency(self):
        self.assertEqual(logic.minimum_sop(1, set(), {1}), ())
        self.assertEqual(logic.minimum_sop(1, {0}, {1}), ("-",))
        for n in (1, 2, 3, 4):
            codes = logic.gray_labels(n)
            self.assertEqual(len(set(codes)), 2 ** n)
            pairs = zip(codes, codes[1:] + codes[:1])
            self.assertTrue(all(sum(a != b for a, b in zip(p, q)) == 1 for p, q in pairs))

    def test_kmap_cli_validation(self):
        result = cli("logic_table.py", "kmap", "--vars", "ABCD", "--ones", "0,2,8", "--dc", "10")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("B′D′ 覆盖 m0, m2, m8, m10", result.stdout)
        self.assertEqual(cli("logic_table.py", "kmap", "--vars", "AB", "--ones", "4").returncode, 2)
        self.assertEqual(cli("logic_table.py", "kmap", "--vars", "AB", "--ones", "2", "--dc", "2").returncode, 2)


class TimingTests(unittest.TestCase):
    def setUp(self):
        self.period_args = list(map(D, ("8", "2", "5", "1", ".5", ".7", ".8")))
        self.uncertainty_args = list(map(D, (".4", ".2", ".1")))

    def test_slack_and_frequency_example(self):
        self.assertEqual(timing.margins(*self.period_args, *self.uncertainty_args),
                         (D(".2"), D("-.1"), D("7.8")))

    def test_period_only_changes_setup(self):
        fast = timing.margins(*self.period_args, *self.uncertainty_args)
        self.period_args[0] += D("4")
        slow = timing.margins(*self.period_args, *self.uncertainty_args)
        self.assertEqual(slow[0] - fast[0], D(4))
        self.assertEqual(slow[1:], fast[1:])

    def test_skew_sign_and_zero_slack(self):
        self.assertEqual(timing.margins(*self.period_args, D(0)), (D(0), D(".4"), D(8)))
        self.assertEqual(timing.margins(*self.period_args, D("-.5")),
                         (D("-.5"), D(".9"), D("8.5")))

    def test_validation(self):
        with self.assertRaises(ValueError):
            timing.margins(*self.period_args, D("NaN"))
        with self.assertRaises(ValueError):
            timing.margins(*self.period_args, D(0), D("-1"))
        self.period_args[1] = D(".4")
        with self.assertRaises(ValueError):
            timing.margins(*self.period_args)

    def test_cli_exit_codes(self):
        flags = ("--period", "8", "--cq-max", "2", "--logic-max", "5", "--setup", "1",
                 "--cq-min", ".5", "--logic-min", ".7", "--hold", ".8")
        self.assertEqual(cli("timing_check.py", *flags).returncode, 0)
        failed = cli("timing_check.py", *flags, "--skew", ".4", "--hold-u", ".1")
        self.assertEqual(failed.returncode, 1)
        self.assertIn("-0.1000 ns", failed.stdout)
        self.assertEqual(cli("timing_check.py", *flags, "--hold-u", "nan").returncode, 2)


def attrs(component):
    return {item.attrib["name"]: item.attrib["val"] for item in component.findall("a")}


def point(x, y):
    return f"({x},{y})"


class AssetsTests(unittest.TestCase):
    def test_local_markdown_links(self):
        for document in ROOT.rglob("*.md"):
            for link in re.findall(r"(?<!!)\]\(([^)\s]+)\)|!\[[^\]]*\]\(([^)\s]+)\)", document.read_text(encoding="utf-8")):
                target = next(part for part in link if part)
                if "://" not in target and not target.startswith("#"):
                    self.assertTrue((document.parent / target.split("#")[0]).resolve().exists(),
                                    (document.name, target))

    def test_svg_assets_are_well_formed(self):
        files = sorted((ROOT / "assets/diagrams").glob("*.svg"))
        self.assertEqual(len(files), 2)
        for f in files:
            svg = ET.parse(f).getroot()
            self.assertEqual(svg.tag.rsplit("}", 1)[-1], "svg")
            self.assertGreater(float(svg.attrib["width"]), 0)
            self.assertTrue(svg.findall("{*}title"))
            self.assertTrue(svg.findall(".//{*}path"))

    def test_spice_switch_connections(self):
        rows = asset("examples/spice/cmos-gates.cir").read_text().splitlines()
        switches = [line.split()[:6] for line in rows if line.startswith("M")]
        self.assertEqual(len(switches), 10)
        for _, _, _, _, bulk, model in switches:
            self.assertEqual(bulk, "VDD" if model == "PDEV" else "0")
        for a, b in product((0, 1), repeat=2):
            gates = {"A": a, "B": b}
            graph = {}
            for _, drain, gate, source, _, model in switches:
                if gates[gate] == int(model == "NDEV"):
                    graph.setdefault(drain, set()).add(source)
                    graph.setdefault(source, set()).add(drain)

            def connected(start):
                seen, pending = set(), {start}
                while pending:
                    node = pending.pop()
                    seen.add(node)
                    pending.update(graph.get(node, set()) - seen)
                return seen

            self.assertNotIn("0", connected("VDD"))
            for pin, expected in (("YINV", 1-a), ("YNAND", 1-(a & b)), ("YNOR", 1-(a | b))):
                self.assertEqual(connected(pin) & {"VDD", "0"}, {"VDD" if expected else "0"})

    def test_logisim_wiring_against_test_vectors(self):
        project = ET.parse(asset("examples/logisim/full-adder.circ")).getroot()
        circuit = project.find("circuit")
        self.assertEqual(circuit.attrib["name"], "full_adder")
        components = circuit.findall("comp")
        links = {}
        for wire in circuit.findall("wire"):
            a, b = wire.attrib["from"], wire.attrib["to"]
            self.assertNotIn(a, links)
            self.assertNotIn(b, links)
            links[a], links[b] = b, a
        tunnels = {part.attrib["loc"]: attrs(part)["label"]
                   for part in components if part.attrib["name"] == "Tunnel"}
        gate_rows = []
        in_labels, out_labels = set(), set()
        for part in components:
            name, place = part.attrib["name"], part.attrib["loc"]
            data = attrs(part)
            if name == "Pin":
                label = data["label"]
                self.assertEqual(tunnels[links[place]], label)
                pool = in_labels if data["type"] == "input" else out_labels
                pool.add(label)
            elif name.endswith(" Gate"):
                x, y = map(int, place[1:-1].split(","))
                kind = name.split()[0]
                self.assertEqual(data, {"size": "30", "inputs": "2"})
                left = x - (40 if kind == "XOR" else 30)
                gate_rows.append((y, kind, tunnels[links[point(left, y-10)]],
                                  tunnels[links[point(left, y+10)]], tunnels[links[place]]))
        self.assertEqual(in_labels, {"A", "B", "Cin"})
        self.assertEqual(out_labels, {"S", "Cout"})
        self.assertEqual(len(gate_rows), 5)
        vectors = asset("examples/logisim/full-adder-vectors.txt").read_text().splitlines()
        fields = [row.split() for row in vectors if row and not row.startswith("#")]
        self.assertEqual(fields[0], ["A", "B", "Cin", "S", "Cout"])
        self.assertEqual({tuple(row[:3]) for row in fields[1:]}, set(product("01", repeat=3)))
        for a, b, cin, s, cout in (map(int, row) for row in fields[1:]):
            values = dict(zip(("A", "B", "Cin"), (a, b, cin)))
            for _, kind, lhs, rhs, out in sorted(gate_rows):
                self.assertNotIn(out, values)
                values[out] = logic.GATES[kind](values[lhs], values[rhs])
            self.assertEqual((values["S"], values["Cout"]), (s, cout))
            self.assertEqual(s + 2 * cout, a + b + cin)


if __name__ == "__main__":
    unittest.main()
