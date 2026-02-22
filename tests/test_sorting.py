from list_operations.sorting import bubble_sort, sort_by_distance, sort_numbers


def test_sort_numbers_copy():
    nums = [3, 1, 2]
    out = sort_numbers(nums)
    assert out == [1, 2, 3]
    assert nums == [3, 1, 2]


def test_sort_numbers_desc():
    assert sort_numbers([3, 1, 2], descending=True) == [3, 2, 1]


def test_sort_by_distance():
    assert sort_by_distance([7, 1, 9, 2], target=5) == [7, 2, 1, 9]


def test_bubble_sort():
    assert bubble_sort([5, 2, 9, 1]) == [1, 2, 5, 9]