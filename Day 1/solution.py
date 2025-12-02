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
# Part 1
def rotate_dial(starting_position: int, direction: Direction, amount: int):
    position = starting_position
    match direction:
        case Direction.Left:
            position -= amount
        case Direction.Right:
            position += amount
    return position % 100

def count_ending_zeros(starting_position:int, instructions: list[tuple[Direction, int]]) -> int:
    zeros = 0
    for direction, amount in instructions:
        starting_position = rotate_dial(starting_position, direction, amount)
        if starting_position == 0:
            zeros += 1
    return zeros

# Part 2
def count_all_zeros(starting_position: int, instructions: list[tuple[Direction, int]]) -> int:
    zeros = 0
    for direction, amount in instructions:
        ending_position = rotate_dial(starting_position, direction, amount)
        # Count an ending zero
        if ending_position == 0:
            zeros += 1
        else:
            # Count a move that passed through zero
            match direction:
                case Direction.Left:
                    if ending_position > starting_position != 0:
                        zeros += 1
                case Direction.Right:
                    if ending_position < starting_position != 0:
                        zeros += 1
        # Count each full rotation
        zeros += amount // 100
        starting_position = ending_position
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
        # Part 1 Tests
        assert get_dial_rotations(SAMPLE_INPUT) == [
            (Direction.Left, 4), (Direction.Right, 10),
            (Direction.Left, 56), (Direction.Left, 15),
            (Direction.Right, 19), (Direction.Left, 4)
        ]
        PUZZLE_SAMPLE = get_dial_rotations(
            ["L68","L30","R48","L5","R60","L55","L1","L99","R14","L82"]
        )
        SAMPLE_ROTATIONS = get_dial_rotations(SAMPLE_INPUT)
        assert rotate_dial(50, Direction.Left, 4) == 46
        assert rotate_dial(50, Direction.Right, 4) == 54
        assert rotate_dial(95, Direction.Right, 10) == 5
        assert rotate_dial(5, Direction.Left, 10) == 95
        assert rotate_dial(50, Direction.Right, 500) == 50
        assert count_ending_zeros(50, SAMPLE_ROTATIONS) == 2
        # Check the example
        assert count_ending_zeros(50, PUZZLE_SAMPLE) == 3
        # Part 2 Tests
        assert count_all_zeros(50, SAMPLE_ROTATIONS) == 3
        assert count_all_zeros(50, PUZZLE_SAMPLE) == 6
        assert count_all_zeros(50, [(Direction.Right, 1000)]) == 10

    # Part 1 solution
    print(f"Password: {count_ending_zeros(50, get_dial_rotations(get_puzzle_input().splitlines()))}")
    print(f"0x434C49434B Password: "
          f"{count_all_zeros(50, get_dial_rotations(get_puzzle_input().splitlines()))}"
    )