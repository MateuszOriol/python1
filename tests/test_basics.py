from list_operations.basics import remove_all, top_n, unique_keep_order


def test_top_n():
    assert top_n([7, 1, 9, 2], 2) == [9, 7]
    assert top_n([1, 2], 0) == []


def test_unique_keep_order():
    assert unique_keep_order([7, 1, 7, 3, 1]) == [7, 1, 3]


def test_remove_all():
    assert remove_all([1, 2, 2, 3], 2) == [1, 3]