"""
3090. Maximum Length Substring With Two Occurrences
https://leetcode.com/problems/maximum-length-substring-with-two-occurrences/

Difficulty : Easy
Date       : 2026-08-14
Pattern    : Sliding window (variable size)

Problem
-------
Given a string s, return the maximum length of a substring such that it contains
at most two occurrences of each character.

Trigger
-------
All three sliding-window signals are present:
  1. contiguous  -> "substring"
  2. extremum    -> "maximum length"
  3. monotone    -> adding a character can only push a count up, never repair a
                    violation
=> variable-size sliding window, O(n).

Approach
--------
Keep a window [left, right] and a count of each character inside it.

  expand  admit s[right], bump its count
  shrink  while s[right] now appears more than twice, drop s[left] and advance
  record  best = max(best, right - left + 1)

Only counts[s[right]] needs checking. The window was valid before the insert, so
the character just added is the only one that can have broken the rule -- no need
to scan the whole dictionary.

Complexity
----------
Time  : O(n)  -- left and right each cross the string once, never backwards, so
                 every character enters and leaves the window at most once.
Space : O(1)  -- at most 26 keys in the dict.

Mistakes I made
---------------
- Started with "compare each character to its neighbour". Wrong frame: the
  constraint is about how often a character appears ANYWHERE in the window, not
  about adjacency. "aabb" is valid at length 4.
- Guessed answers by eyeballing instead of hand-simulating the window.
- Conflated the violating count (3) with the window length (also 3 by coincidence).
- Thought per-substring instead of keeping ONE running `best` across the sweep.
  `best` only ever goes up; a shorter window later cannot lower it.
- Wrote `counts[s[right]]` as `s[right]` -- comparing a character to an int.

Hand trace, s = "ababbcbcca"  ->  4
---------------------------------------
 r  char  window   tally        valid              len  best
 0  a     a        a1           ok                  1    1
 1  b     ab       a1 b1        ok                  2    2
 2  a     aba      a2 b1        ok                  3    3
 3  b     abab     a2 b2        ok                  4    4   <- answer found here
 4  b     ababb    a2 b3        shrink -> abb       3    4
 5  c     abbc     a1 b2 c1     ok                  4    4
 6  b     abbcb    b3           shrink -> bcb       3    4
 7  c     bcbc     b2 c2        ok                  4    4
 8  c     bcbcc    c3           shrink -> bcc       3    4
 9  a     bcca     b1 c2 a1     ok                  4    4

Family
------
Same code, one number changes:
    LC 3     no repeating characters    counts[s[right]] > 1
    LC 3090  at most 2 occurrences      counts[s[right]] > 2
    LC 2958  at most k occurrences      counts[s[right]] > k
"""

from collections import defaultdict


class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        counts = defaultdict(int)
        left = 0
        best = 0

        for right in range(len(s)):
            counts[s[right]] += 1                   # expand

            while counts[s[right]] > 2:             # shrink while invalid
                counts[s[left]] -= 1
                left += 1

            best = max(best, right - left + 1)      # record

        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maximumLengthSubstring("bcbbbcba") == 4
    assert sol.maximumLengthSubstring("aaaa") == 2
    assert sol.maximumLengthSubstring("ababbcbcca") == 4
    assert sol.maximumLengthSubstring("a") == 1
    assert sol.maximumLengthSubstring("aabb") == 4
    print("all passed")
