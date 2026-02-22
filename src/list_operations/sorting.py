from __future__ import annotations


def sort_numbers(nums: list[int], descending: bool = False) -> list[int]:
    """Return a sorted copy"""
    return sorted(nums, reverse=descending)


def sort_by_distance(nums: list[int], target: int) -> list[int]:
    """Sort by which number is the closest to the target"""
    return sorted(nums, key=lambda x: abs(x - target))


def bubble_sort(nums: list[int]) -> list[int]:
    """Classic O(n^2) bubble sort"""
    a = nums[:]
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a