# Pattern log

The lookup table I'm building in my head: **problem phrasing → pattern**.
Read this every Sunday before re-solving failures.

---

## 1. Sliding window (variable size)

**Triggers** — needs all three:
1. The answer is a **contiguous** subarray / substring.
2. The words *longest / shortest / maximum / minimum / count of*.
3. A constraint that gets **monotonically worse** as the window grows
   (adding an element can never repair a violation).

Three for three → O(n) sliding window, not the O(n²) nested loop.

**Skeleton:** [`templates/sliding_window.py`](templates/sliding_window.py)

```python
for right in range(len(s)):
    counts[s[right]] += 1              # 1. expand
    while <invalid>:                   # 2. shrink  (while, never if)
        counts[s[left]] -= 1
        left += 1
    best = max(best, right - left + 1) # 3. record, AFTER the shrink loop
```

**The family.** Same code, one number changes:

| Problem | Condition |
|---|---|
| LC 3 — no repeating characters | `counts[s[right]] > 1` |
| LC 3090 — at most 2 occurrences | `counts[s[right]] > 2` |
| LC 2958 — at most `k` occurrences | `counts[s[right]] > k` |

**Things I get wrong:**
- Used `if` where it must be `while` — one new element can force several removals.
- Recorded `best` *inside* the shrink loop instead of after it.
- Only `counts[s[right]]` needs checking, not the whole dict — the window was
  valid before the insert, so only the inserted character can have broken it.
- For **minimum**-window problems the structure flips: shrink while **valid**,
  and record *inside* that loop.

**Complexity argument to say out loud:** `left` and `right` each cross the input
once and never move backwards → each element enters and leaves at most once →
**O(n)**, despite the nested loop. Space O(1) for a fixed alphabet.

**Solved:** 3090
**Queue:** 2958, 3, 209, 424, 567, 76, 1004

---

## Amazon roadmap

Tiered by how often it actually shows up in an Amazon loop.

**Tier 1 — near-guaranteed, know cold**
Hashmaps · Sliding window / two pointers · Grid BFS & DFS · Heap / top-K ·
Trees (DFS + level-order BFS) · Intervals · Linked lists · Stack / monotonic stack

**Tier 2 — regular**
Binary search (incl. on the answer) · Backtracking · Topological sort & union-find ·
Trie · Design problems (LRU cache, hit counters)

**Tier 3 — basics only**
1-D DP · 2-D DP · Greedy

**Skip:** bitmask DP, segment trees, advanced string algorithms, bit-manipulation puzzles.

Highest-signal Amazon problems: **200** (Number of Islands) · **146** (LRU Cache) ·
**973** (K Closest Points) · **253** (Meeting Rooms II) · **1192** (Critical Connections)

---

## Weekly shape

- **Mon–Fri** — one pattern, 2 problems/day, 30-minute rule enforced.
- **Wed + Fri** — 20 min writing one Leadership Principle story (STAR, "I" not "we", with a metric).
- **Sat** — 3 mixed problems, pattern unknown in advance. The only real recognition training.
- **Sun** — re-read this file, re-solve 2 past failures cold.
