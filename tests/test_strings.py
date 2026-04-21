"""Tests for string algorithms."""

import pytest
from algorithms.strings.substring_search import (
    naive_search, kmp_search, boyer_moore_search, rabin_karp_search
)
from algorithms.strings.two_pointers import (
    is_palindrome, find_pair_sum, find_all_pairs_sum,
    remove_duplicates, merge_sorted_arrays,
    max_area_container, three_sum
)


class TestSubstringSearch:
    """Test cases for substring search algorithms."""

    @pytest.mark.parametrize("search_func", [
        naive_search,
        kmp_search,
        boyer_moore_search,
        rabin_karp_search,
    ])
    @pytest.mark.parametrize("text,pattern,expected", [
        ("hello", "ll", [2]),
        ("ABABABCABAB", "ABAB", [0, 2, 7]),
        ("aaaaa", "aa", [0, 1, 2, 3]),
        ("abcdef", "xyz", []),
        ("", "a", []),
        ("abc", "", []),
        ("mississippi", "iss", [1, 4]),
    ])
    def test_search(self, search_func, text, pattern, expected):
        result = search_func(text, pattern)
        assert result == expected


class TestTwoPointers:
    """Test cases for two pointers technique."""

    def test_is_palindrome(self):
        assert is_palindrome("racecar") is True
        assert is_palindrome("hello") is False
        assert is_palindrome("") is True
        assert is_palindrome("a") is True

    def test_find_pair_sum(self):
        arr = [1, 2, 3, 4, 6]
        result = find_pair_sum(arr, 6)
        assert result == (1, 3)  # arr[1] + arr[3] = 2 + 4 = 6

        assert find_pair_sum(arr, 20) is None

    def test_find_all_pairs_sum(self):
        arr = [1, 2, 3, 4, 5, 6]
        result = find_all_pairs_sum(arr, 7)
        assert result == [(0, 5), (1, 4), (2, 3)]

    def test_remove_duplicates(self):
        arr = [1, 1, 2, 2, 3, 4, 4]
        new_len = remove_duplicates(arr)
        assert new_len == 4
        assert arr[:new_len] == [1, 2, 3, 4]

    def test_merge_sorted_arrays(self):
        arr1 = [1, 3, 5]
        arr2 = [2, 4, 6]
        result = merge_sorted_arrays(arr1, arr2)
        assert result == [1, 2, 3, 4, 5, 6]

    def test_max_area_container(self):
        heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]
        assert max_area_container(heights) == 49

    def test_three_sum(self):
        arr = [-1, 0, 1, 2, -1, -4]
        result = three_sum(arr, 0)
        assert len(result) == 2
        indices = [set(t) for t in result]
        assert {0, 1, 2} in indices
        assert {0, 3, 4} in indices