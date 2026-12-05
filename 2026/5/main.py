import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from base import Solution


class Boiler(Solution):
    def process_input(self, filename):
        with open(filename, encoding="utf-8") as f:
            return [
                [token[1:-1] for token in line.split()] for line in f if line.strip()
            ]

    def press(self, button: str, curr: str) -> str:
        if button == "oct":
            return oct(int(curr))[2:]
        if button == "bksp":
            return curr[:-1] or "0"
        if button.startswith("*"):
            return str(int(curr) * int(button[1:]))
        if button.startswith("/"):
            return str(int(curr) // int(button[1:]))
        if "->" in button:
            old, new = button.split("->")
            return str(int(curr.replace(old, new)))

        return button if curr == "0" else curr + button

    def part_1(self, buttons, max_iterations):
        unique_vals = {"0"}
        bfs = {"0"}

        for _ in range(max_iterations):
            reached = {self.press(button, value) for value in bfs for button in buttons}
            bfs = reached - unique_vals
            unique_vals |= bfs
        return sum([int(i) for i in unique_vals])

    def part_2(self, buttons, max_digits):
        unique_vals = {"0"}
        bfs = {"0"}

        while bfs:
            reached = {self.press(button, value) for value in bfs for button in buttons}
            bfs = {v for v in reached if len(v) <= max_digits} - unique_vals
            unique_vals |= bfs

        return sum(int(v) for v in unique_vals)

    def run(self, filename=None):
        data = self.process_input(filename or self.default_filename)
        for d in data:
            print("1:", self.part_1(d, 3))
            print("2:", self.part_2(d, 4))


if __name__ == "__main__":
    Boiler.main()
