import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from base import Solution


class Boiler(Solution):
    def process_input(self, filename):
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                print(line.strip())

    def part_1(self, data): ...

    def part_2(self, data): ...


if __name__ == "__main__":
    Boiler.main()
