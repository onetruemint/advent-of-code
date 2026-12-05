import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from base import Solution

TREE_CHAR = "#"


class Boiler(Solution):
    def process_input(self, filename):
        tests = []
        corners = set()
        rows = 0
        cols = 0
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line == "end":
                    tests.append((corners, rows, cols))
                    corners = set()
                    rows = 0
                    cols = 0
                    continue
                rows += 1
                cols = len(line)

                for col, c in enumerate(line):
                    if c == TREE_CHAR:
                        corners.add((rows - 1, col))

        return tests

    def part_1(self, data):
        corners, rows, cols = data

        squares = 0

        for tlr, tlc in corners:
            for trc in range(tlc + 1, cols + 1):
                if (tlr, trc) in corners:
                    dc = trc - tlc
                    br = tlr + dc
                    if br < rows and (br, tlc) in corners and (br, trc) in corners:
                        squares += 1

        return squares

    def part_2(self, data):
        corners, rows, cols = data

        squares = 0

        for tlr, tlc in corners:
            for trr in range(tlr, rows):
                for trc in range(tlc + 1, cols):
                    if (trr, trc) not in corners:
                        continue

                    dr, dc = trr - tlr, trc - tlc

                    bl = (tlr + dc, tlc - dr)
                    br = (trr + dc, trc - dr)

                    if bl in corners and br in corners:
                        squares += 1

        return squares

    def run(self, filename=None):
        data = self.process_input(filename or self.default_filename)
        for d in data:
            print("1:", self.part_1(d))
            print("2:", self.part_2(d))


if __name__ == "__main__":
    Boiler.main()
