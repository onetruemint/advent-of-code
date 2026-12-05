import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from base import Solution

PATTERN = "roygbv"


class Puzzle2(Solution):
    def process_input(self, filename):
        instructions = []
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                instructions.append(line.strip())
        return instructions

    def distance(self, start, end):
        dist = PATTERN.find(end) - PATTERN.find(start)
        if dist <= 0:
            dist += 6
        return dist

    def part_1(self, data: str):
        total = 0
        curr = "r"

        for letter in data:
            total += self.distance(curr, letter)
            curr = letter

        return total

    def part_2(self, data: str):
        count = Counter(data)
        visited = set()
        curr = "r"

        new_path = ""

        for _ in range(len(count)):
            max_dist, next_letter = 0, curr
            for letter in count:
                if letter in visited:
                    continue
                dist = self.distance(curr, letter)
                if dist > max_dist:
                    max_dist = dist
                    next_letter = letter
            new_path += next_letter * count[next_letter]
            visited.add(next_letter)

        return self.part_1(new_path)

    def run(self, filename=None):
        data = self.process_input(filename or self.default_filename)
        print(data)
        for instruction in data:
            print("1:", self.part_1(instruction))
            print("2:", self.part_2(instruction))


if __name__ == "__main__":
    Puzzle2.main()
