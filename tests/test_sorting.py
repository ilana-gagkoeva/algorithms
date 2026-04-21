"""Tests for sorting algorithms."""

import pytest
from algorithms.sorting.quicksort import quicksort, quicksort_three_way
from algorithms.sorting.mergesort import mergesort, mergesort_inplace
from algorithms.sorting.heapsort import heapsort


class TestSorting:
    """Test cases for sorting algorithms."""

    @pytest.mark.parametrize("sort_func", [
        quicksort,
        quicksort_three_way,
        mergesort,
        mergesort_inplace,
        heapsort,
    ])
    @pytest.mark.parametrize("input_arr,expected", [
        ([], []),
        ([1], [1]),
        ([2, 1], [1, 2]),
        ([3, 1, 2], [1, 2, 3]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
        ([3, 1, 4, 1, 5, 9, 2, 6], [1, 1, 2, 3, 4, 5, 6, 9]),
        ([-3, 5, -1, 0, 2, -4], [-4, -3, -1, 0, 2, 5]),
    ])
    def test_sort_integers(self, sort_func, input_arr, expected):
        """Test sorting with integer arrays."""
        arr_copy = input_arr.copy()
        result = sort_func(arr_copy)

        if sort_func in [mergesort]:
            # mergesort returns new array
            assert result == expected
        else:
            # Other sorts are in-place
            assert arr_copy == expected

    def test_quicksort_strings(self):
        """Test quicksort with strings."""
        arr = ["banana", "apple", "cherry", "date"]
        quicksort(arr)
        assert arr == ["apple", "banana", "cherry", "date"]

    def test_mergesort_stability(self):
        """Test mergesort stability."""
        # Create objects with same sort key but different additional data
        items = [(2, "b"), (2, "a"), (1, "c")]
        sorted_items = mergesort(items)
        assert sorted_items == [(1, "c"), (2, "b"), (2, "a")]

    def test_heapsort_large_array(self):
        """Test heapsort with large array."""
        import random
        arr = list(range(1000))
        random.shuffle(arr)
        heapsort(arr)
        assert arr == list(range(1000))

    def test_quicksort_three_way_duplicates(self):
        """Test three-way quicksort with many duplicates."""
        arr = [5, 5, 5, 1, 1, 1, 3, 3, 3, 2, 2, 2]
        quicksort_three_way(arr)
        assert arr == [1, 1, 1, 2, 2, 2, 3, 3, 3, 5, 5, 5]