# Day 14 · 14-oct (Wed)

**Topic**: Window + condition tracking

**DON'T REACH FOR**: `Counter` inside the loop. Track the maximum frequency in a running variable when needed.

## Problems & Solutions

### Problem 1: Max Consecutive Ones III

- **Solution File**: [`problem_1_max_consecutive_ones_iii.py`](./problem_1_max_consecutive_ones_iii.py)
- **Approach**: Spend one flip from the budget when a zero enters the window. If the budget becomes negative, move the left edge until a zero leaves and restores the budget.
  Track the longest valid window after each expansion.
- **Time Complexity**: `O(N)` because both pointers advance at most `N` times.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No failing case was identified. With `k = 0`, every zero is excluded immediately, and an all-zero input returns `0`.

### Problem 2: Longest Repeating Character Replacement

- **Solution File**: [`problem_2_longest_repeating_character_replacement.py`](./problem_2_longest_repeating_character_replacement.py)
- **Approach**: Update the window's letter counts as the pointers advance. Keep the highest frequency seen so far and shrink when the window exceeds that frequency plus `k`.
  The stored frequency can exceed the current window's maximum after shrinking, but a new best length is reached only when an actual window supports it.
- **Time Complexity**: `O(N)` because each pointer advances at most `N` times.
- **Space Complexity**: `O(1)` auxiliary space for 26 uppercase-letter counts.
- **Edge Case Missed on First Attempt**: No failing case was identified. With `k = 0`, the result is the length of the longest run of identical characters.

### Problem 3: Longest Substring Without Repeating Characters

Awaiting submission.

## Discord Submission Command

Use this command once all three solution files are published.

```text
/done day14 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/14-oct/problem_1_max_consecutive_ones_iii.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/14-oct/problem_2_longest_repeating_character_replacement.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/14-oct/problem_3_longest_substring_without_repeating_characters.py
```
