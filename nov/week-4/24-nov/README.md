# Day 24 · 24-nov (Tue)

**Topic** — Palindrome depth (expand around center)

**DON'T REACH FOR** — `s[::-1]` inside the loop. Expand from the center index.

## Problems & Solutions

### Problem 1 · Longest Palindromic Substring (expand around center)

- **Solution File** — [problem_1_longest_palindromic_substring_expand_around_center.py](./problem_1_longest_palindromic_substring_expand_around_center.py)
- **Approach** — Expand from each character and each gap between characters to find odd- and even-length palindromes.
  Track the bounds of the longest one and slice the string once at the end.
- **Time Complexity** — `O(N²)` in the worst case for a string of length `N`.
- **Space Complexity** — `O(1)` auxiliary space, excluding the returned substring.
- **Edge Case Missed on First Attempt** — For `"cbbd"`, the longest palindrome is `"bb"` and its center lies between two characters.

### Problem 2 · Palindromic Substrings (count)

Pending Day 24 submission.

### Problem 3 · Shortest Palindrome (easy approach)

Pending submission.

## Discord Submission Command

Replace the two placeholders once the remaining Day 24 solutions are pushed.

```text
/done day24 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/nov/week-4/24-nov/problem_1_longest_palindromic_substring_expand_around_center.py <link_to_prob_2> <link_to_prob_3>
```
