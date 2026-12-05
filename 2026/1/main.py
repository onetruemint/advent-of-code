import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from base import Solution


class Puzzle1(Solution):
    def process_input(self, filename):
        l = []

        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                l.append(line.strip())

        return l

    def get_list(self, data: list[str]) -> list[str]:
        count = defaultdict(int)

        for n in data:
            count[int(n)] += 1

        sorted_nums = [(freq, num) for num, freq in count.items()]
        sorted_nums = sorted(sorted_nums, key=lambda x: x[0])

        print(sorted_nums)
        return sorted_nums

    def part_1(self, data):
        res = 1

        for i in self.get_list(data)[-3:]:
            res *= i[1]

        return res

    def part_2(self, data):
        res = 1

        for i in self.get_list(data)[:3]:
            res *= i[1]

        return res


if __name__ == "__main__":
    Puzzle1.main()
