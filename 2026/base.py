import argparse
from abc import ABC, abstractmethod


class Solution(ABC):
    default_filename = "./input.txt"

    @abstractmethod
    def process_input(self, filename): ...
    @abstractmethod
    def part_1(self, data): ...
    @abstractmethod
    def part_2(self, data): ...

    def run(self, filename=None):
        data = self.process_input(filename or self.default_filename)
        print("1:", self.part_1(data))
        print("2:", self.part_2(data))

    @classmethod
    def main(cls):
        parser = argparse.ArgumentParser(description="Process a file")
        parser.add_argument("-f", "--filename")
        args = parser.parse_args()
        cls().run(args.filename)
