import pytest
from utils import find_duplicates

@pytest.mark.parametrize("items, expected",[
    ([1, 2, 3, 2, 1], {1,2}),
    (["a", "b"], set()),
    ([],set()),
    ([5, 5, 5],{5})], ids=["has_duplicates", "no_duplicates", "empty_list", "triple_counts_once"])
def test_find_dupes(items, expected):
    assert find_duplicates(items) == expected