import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from base import Solution

BARCODE = "roygbv"
WILDCARD = "?"


class Boiler(Solution):
    def process_input(self, filename):
        return [line.strip() for line in open(filename) if line.strip()]

    def part_1(self, data):
        for stamp in range(1, len(data) + 1):
            ok = True
            for start in range(stamp):
                colors = {color for color in data[start::stamp] if color != WILDCARD}
                if len(colors) > 1:
                    ok = False
                    break
            if ok:
                return stamp

    def run(self, filename=None):
        data = self.process_input(filename or self.default_filename)
        p1 = 0
        for d in data:
            p1 += self.part_1(d)
        print("1:", p1)
        print("2:", self.part_1("".join(data)))


if __name__ == "__main__":
    Boiler.main()
