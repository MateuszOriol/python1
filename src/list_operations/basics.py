from __future__ import annotations


def top_n(nums: list[int], n: int) -> list[int]:
    """Return N largest numbers (descending)"""
    if n < 0:
        raise ValueError("n must be >= 0")
    return sorted(nums, reverse=True)[:n]


def unique_keep_order(items: list[int]) -> list[int]:
    """Remove duplicates but keep original order"""
    seen: set[int] = set()
    out: list[int] = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def remove_all(items: list[int], value: int) -> list[int]:
    """Return a new list without any occurrences of value"""
    return [x for x in items if x != value]