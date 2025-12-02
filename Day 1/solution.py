import os
from enum import StrEnum

# Boiler Plate Input (TODO: Move to a util file)
def read_input(filepath: str) -> str:
    with open(filepath, 'r') as f:
        return f.read()

def get_puzzle_input() -> str:
    path = os.getcwd()
    content = read_input(path + "/input.txt")
    return content

# Definitions
class Direction(StrEnum):
    Left = 'L'
    Right = 'R'

# Day 1 Input Parsing
def get_dial_rotations(instructions: list[str]) -> list[tuple[Direction, int]]:
    split_instructions = [
        (x[0], x[1:]) for x in instructions
    ]
    return [
        (Direction(direction), int(amount)) for direction, amount in split_instructions
    ]

# Day 1 Solution
def rotate_dial(starting_position: int, direction: Direction, amount: int):
    position = starting_position
    match direction:
        case Direction.Left:
            position -= amount
            while position < 0:
                position = 100 + position
        case Direction.Right:
            position += amount
            while position > 99:
                position = position - 100
    return position

def count_zeros(starting_position:int, instructions: list[tuple[Direction, int]]) -> int:
    zeros = 0
    for direction, amount in instructions:
        starting_position = rotate_dial(starting_position, direction, amount)
        if starting_position == 0:
            zeros += 1
        #     print(f"{direction},{amount} hit 0. That's {zeros}")
        # else:
        #     print(f"{direction},{amount}. Point to {starting_position}")
    return zeros

if __name__ == "__main__":
    # Test Cases
    if True:
        SAMPLE_INPUT = [
            "L4", "R10",  # Simple Left/Right
            "L56",  # Hit 0
            "L15",  # Roll past zero
            "R19",  # Roll past 99
            "L4",  # Hit 0
        ]
        assert get_dial_rotations(SAMPLE_INPUT) == [
            (Direction.Left, 4), (Direction.Right, 10),
            (Direction.Left, 56), (Direction.Left, 15),
            (Direction.Right, 19), (Direction.Left, 4)
        ]
        assert rotate_dial(50, Direction.Left, 4) == 46
        assert rotate_dial(50, Direction.Right, 4) == 54
        assert rotate_dial(95, Direction.Right, 10) == 5
        assert rotate_dial(5, Direction.Left, 10) == 95
        assert rotate_dial(50, Direction.Right, 500) == 50
        assert count_zeros(50, get_dial_rotations(SAMPLE_INPUT)) == 2
        # Check the example
        assert count_zeros(
            50,
            get_dial_rotations(["L68","L30","R48","L5","R60","L55","L1","L99","R14","L82"])
        ) == 3

    # Part 1 solution
    print(f"Password: {count_zeros(50, get_dial_rotations(get_puzzle_input().splitlines()))}")