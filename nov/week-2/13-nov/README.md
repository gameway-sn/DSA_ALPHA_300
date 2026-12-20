# Day 13 · 13-nov (Fri)

**Topic** — Isomorphism (bijective dict pattern)

**DON'T REACH FOR** — `zip + set` tricks. Build two dicts explicitly.

## Problems & Solutions

### Problem 1 · Isomorphic Strings

- **Solution File** — [problem_1_isomorphic_strings.py](./problem_1_isomorphic_strings.py)
- **Approach** — Check that the strings have equal lengths, then walk paired characters with `zip`.
  Track the mapping in both directions and return false if either dictionary records a conflicting pair.
- **Time Complexity** — `O(N)` expected for strings of equal length `N`.
- **Space Complexity** — `O(K)` auxiliary space for up to `K` distinct mapped characters per string.
- **Edge Case Missed on First Attempt** — With `s = "ab"` and `t = "cc"`, each source character has a consistent target, but the reverse map detects that both would map to `c` and returns false.

### Problem 2 · Word Pattern

Pending submission.

### Problem 3 · Find and Replace Pattern

Pending submission.

## Discord Submission Command

Replace the two placeholders once the remaining solutions are pushed.

```text
/done day13 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/nov/week-2/13-nov/problem_1_isomorphic_strings.py <link_to_prob_2> <link_to_prob_3>
```
