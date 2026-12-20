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

- **Solution File** — [problem_2_word_pattern.py](./problem_2_word_pattern.py)
- **Approach** — Split the input into words and check that their count matches the pattern length.
  Scan each symbol and word pair, using two dictionaries to enforce a one-to-one mapping.
- **Time Complexity** — `O(S)` expected for an input string of length `S`, including splitting and hashing the words.
- **Space Complexity** — `O(S)` auxiliary space for the split words and the dictionaries.
- **Edge Case Missed on First Attempt** — With pattern `"ab"` and input `"dog dog"`, the reverse dictionary detects that the same word would map to both symbols and returns false.

### Problem 3 · Find and Replace Pattern

Pending submission.

## Discord Submission Command

Replace the final placeholder once the Find and Replace Pattern solution is pushed.

```text
/done day13 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/nov/week-2/13-nov/problem_1_isomorphic_strings.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/nov/week-2/13-nov/problem_2_word_pattern.py <link_to_prob_3>
```
