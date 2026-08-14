"""
Sliding window — reusable skeletons.

Trigger: contiguous subarray/substring + longest/shortest/count + a constraint
that only gets worse as the window grows.

left and right each cross the input once and never move backwards, so every
element enters and leaves the window at most once -> O(n).
"""

from collections import defaultdict


# ---------------------------------------------------------------------------
# 1. VARIABLE window, MAXIMISE  (the common case)
#    "longest window that is still valid"
# ---------------------------------------------------------------------------
def longest_valid(s):
    counts = defaultdict(int)
    left = 0
    best = 0

    for right in range(len(s)):
        counts[s[right]] += 1                   # expand: always admit s[right]

        while counts[s[right]] > 2:             # shrink: `while`, never `if`
            counts[s[left]] -= 1
            left += 1

        best = max(best, right - left + 1)      # record: window is valid here

    return best


# ---------------------------------------------------------------------------
# 2. VARIABLE window, MINIMISE
#    "shortest window that satisfies the requirement"
#    Structure flips: shrink while VALID, record INSIDE the shrink loop.
# ---------------------------------------------------------------------------
def shortest_valid(nums, target):
    left = 0
    total = 0
    best = float("inf")

    for right in range(len(nums)):
        total += nums[right]                    # expand

        while total >= target:                  # while still valid...
            best = min(best, right - left + 1)  # ...record first
            total -= nums[left]                 # ...then shrink
            left += 1

    return best if best != float("inf") else 0


# ---------------------------------------------------------------------------
# 3. FIXED window of size k
#    No shrink loop at all — evict exactly one element per step.
# ---------------------------------------------------------------------------
def best_fixed_window(nums, k):
    window = sum(nums[:k])
    best = window

    for right in range(k, len(nums)):
        window += nums[right] - nums[right - k]
        best = max(best, window)

    return best
