from unittest import case

from day_1.solution import get_puzzle_input
from enum import Enum

# Definitions
class RuleSet(Enum):
    Twice = 0
    AnyRepeating = 1

# Day 2 Input Parsing
def get_product_id_ranges(data: str) -> list[(int, int)]:
    product_ids = data.split(",")
    try:
        return [ (int(x), int(y)) for x, y in [product_id.split("-") for product_id in product_ids]]
    except ValueError as e:
        print(f"INVALID ID Found: {e}")

# Day 2 Solution
def check_single_repeat(product_id: int) -> bool:
    # Returns True if there is a single repeat, else False
    product_id = str(product_id)
    if len(product_id) % 2 != 0:
        return False
    if product_id[:len(product_id) // 2] == product_id[len(product_id) // 2:]:
        return True
    else:
        return False


def check_repeat_of_pattern(sequence: str, pattern="") -> bool:
    # Recursively check if a sequence is composed of a pattern
    matched = ""
    for i, char in enumerate(sequence):
        matched += char
        if matched == pattern:
            # either this is a new repeat or the pattern is invalid
            if i == len(sequence) - 1:
                # End of sequence
                return True
            elif check_repeat_of_pattern(sequence[i+1:], pattern=pattern):
                # Recursion matched the pattern to the end
                return True
            else:
                # Invalid Pattern
                return False
        elif matched != pattern[:len(matched)]:
            # Pattern does not match
            return False
        # Matching so far, continue
    if matched == pattern:
        return True
    else:
        return False

def check_any_repeat(product_id: int) -> bool:
    # Returns True if the product_id can be represented as a repeating set of numbers.
    # Got to build a pattern checker for this one -> use recursion
    product_id = str(product_id)

    pattern = ""
    for i, char in enumerate(product_id):
        if not pattern:
            # Start a pattern
            pattern += char
        elif char == pattern[0]:
            # This could be a repeat
            if check_repeat_of_pattern(product_id[i:], pattern):
                # Found a repeating sequence
                return True
            else:
                # This is not a repeating sequence, add the character to the pattern
                pattern += char
        else:
            # Can't be a repeat, add the character to the pattern
            pattern += char
    if pattern != product_id:
        # Found a repeating pattern
        return True
    else:
        # No repeats
        return False


def is_valid_product_id(product_id: int, ruleset: RuleSet) -> bool:
    match ruleset:
        case RuleSet.Twice:
            return not check_single_repeat(product_id)
        case RuleSet.AnyRepeating:
            return not check_any_repeat(product_id)

def find_invalid_ids_in_range(start: int, stop: int, ruleset: RuleSet) -> list[int]:
    # This is definitely a dumb way to do this. We can almost certainly be smart and eliminate a bunch of values
    # Example: If 12 is valid, then everything until 20 is valid
    # Example: If the number of digits is odd and not all the same then it's valid.
    # Example: If 2021 is valid, then everything up to 2121 is valid and then everything up to 2222 is valid
    # So almost certainly quicker to approach it as finding all possible invalid values in a range.
    invalid_ids = []
    for i in range(start, stop+1):
        if not is_valid_product_id(i, ruleset):
            invalid_ids.append(i)
    return invalid_ids

def find_invalid_ids(product_ids: list[(int, int)], ruleset: RuleSet) -> list[int]:
    invalid_ids = []
    for start, stop in product_ids:
        invalid_ids += find_invalid_ids_in_range(start, stop, ruleset)
    return invalid_ids

if __name__ == "__main__":
    if True:
        # Test Cases
        PUZZLE_SAMPLE = (
            "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,"
            "1698522-1698528,446443-446449,38593856-38593862,565653-565659,"
            "824824821-824824827,2121212118-2121212124"
        )
        assert get_product_id_ranges(PUZZLE_SAMPLE)[:3] == [
            (11,22), (95,115), (998,1012)
        ]

        # Check 'an exact repeat (twice)' Ruleset
        assert is_valid_product_id(10, RuleSet.Twice) == True
        assert is_valid_product_id(11, RuleSet.Twice) == False
        assert is_valid_product_id(101, RuleSet.Twice) == True
        assert is_valid_product_id(1010, RuleSet.Twice) == False
        assert is_valid_product_id(38593859, RuleSet.Twice) == False
        assert is_valid_product_id(3853863948, RuleSet.Twice) == True
        assert is_valid_product_id(222222, RuleSet.Twice) == False

        assert find_invalid_ids_in_range(11, 22, RuleSet.Twice) == [11, 22]
        assert find_invalid_ids_in_range(1188511880, 1188511890, RuleSet.Twice) == [1188511885]
        # Final Test
        assert find_invalid_ids(get_product_id_ranges(PUZZLE_SAMPLE), RuleSet.Twice) == [
            11, 22, 99, 1010, 1188511885, 222222, 446446, 38593859
        ]

        # Check 'any number of exact repeats' Ruleset
        assert is_valid_product_id(1234, RuleSet.AnyRepeating) == True
        assert is_valid_product_id(12341234, RuleSet.AnyRepeating) == False  #1234 two times
        assert is_valid_product_id(1234123, RuleSet.AnyRepeating) == True
        assert is_valid_product_id(123123123, RuleSet.AnyRepeating) == False  #123 three times
        assert is_valid_product_id(123124125, RuleSet.AnyRepeating) == True
        assert is_valid_product_id(1212121212, RuleSet.AnyRepeating) == False # 12 five times
        assert is_valid_product_id(1212121213, RuleSet.AnyRepeating) == True
        assert is_valid_product_id(1111111, RuleSet.AnyRepeating) == False # 1 seven times
        assert is_valid_product_id(1112111, RuleSet.AnyRepeating) == True
        assert is_valid_product_id(3853863948, RuleSet.AnyRepeating) == True
        # Final Test
        assert find_invalid_ids(get_product_id_ranges(PUZZLE_SAMPLE), RuleSet.AnyRepeating) == [
            11, 22, 99, 111, 999, 1010, 1188511885, 222222, 446446, 38593859, 565656, 824824824, 2121212121
        ]

    # Part 1 Solution
    data = get_puzzle_input()
    product_ranges = get_product_id_ranges(data)
    invalid_ids = find_invalid_ids(product_ranges, RuleSet.Twice)
    print(f"Part 1 Solution: {sum(invalid_ids)}")

    # Part 2 Solution
    invalid_ids = find_invalid_ids(product_ranges, RuleSet.AnyRepeating)
    print(f"Part 2 Solution: {sum(invalid_ids)}")