from day_1.solution import get_puzzle_input

# Day 2 Input Parsing
def get_product_id_ranges(data: str) -> list[(int, int)]:
    product_ids = data.split(",")
    try:
        return [ (int(x), int(y)) for x, y in [product_id.split("-") for product_id in product_ids]]
    except ValueError as e:
        print(f"INVALID ID Found: {e}")

def is_valid_product_id(product_id: int) -> bool:
    product_id = str(product_id)
    if len(product_id) % 2 != 0:
        return True
    if product_id[:len(product_id)//2] == product_id[len(product_id)//2:]:
        return False
    else:
        return True

def find_invalid_ids_in_range(start: int, stop: int) -> list[int]:
    # This is definitely a dumb way to do this. We can almost certainly be smart and eliminate a bunch of values
    # Example: If 12 is valid, then everything until 20 is valid
    # Example: If the number of digits is odd and not all the same then it's valid.
    # Example: If 2021 is valid, then everything up to 2121 is valid and then everything up to 2222 is valid
    # So almost certainly quicker to approach it as finding all possible invalid values in a range.
    invalid_ids = []
    for i in range(start, stop+1):
        if not is_valid_product_id(i):
            invalid_ids.append(i)
    return invalid_ids

def find_invalid_ids(product_ids: list[(int, int)]) -> list[int]:
    invalid_ids = []
    for start, stop in product_ids:
        invalid_ids += find_invalid_ids_in_range(start, stop)
    print(invalid_ids)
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
        assert is_valid_product_id(10) == True
        assert is_valid_product_id(11) == False
        assert is_valid_product_id(101) == True
        assert is_valid_product_id(1010) == False
        assert is_valid_product_id(38593859) == False
        assert is_valid_product_id(3853863948) == True
        assert is_valid_product_id(222222) == False
        assert find_invalid_ids_in_range(11, 22) == [11, 22]
        assert find_invalid_ids_in_range(1188511880, 1188511890) == [1188511885]
        assert find_invalid_ids(get_product_id_ranges(PUZZLE_SAMPLE)) == [
            11, 22, 99, 1010, 1188511885, 222222, 446446, 38593859
        ]

    # Part 1 Solution
    data = get_puzzle_input()
    product_ranges = get_product_id_ranges(data)
    invalid_ids = find_invalid_ids(product_ranges)
    print(f"Part 1 Solution: {sum(invalid_ids)}")