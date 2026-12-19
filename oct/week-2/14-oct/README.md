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

#### Alternative Solution (v2)

- **Solution File** — [problem_1_max_consecutive_ones_iii_v2.py](./problem_1_max_consecutive_ones_iii_v2.py)
- **Approach** — Maintain counts of ones and zeros as the window expands. If the zero count exceeds `k`, shrink from the left until the window is valid again.
  Record the largest valid length using the two indices.
- **Time Complexity** — `O(N)` because each pointer advances at most `N` times.
- **Space Complexity** — `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** — No failing case was identified. For `[1, 1, 0, 1]` with `k = 0`, an incoming zero causes the left pointer to pass both leading ones and the zero. The best length remains `2`.

### Problem 2: Longest Repeating Character Replacement

- **Solution File**: [`problem_2_longest_repeating_character_replacement.py`](./problem_2_longest_repeating_character_replacement.py)
- **Approach**: Update the window's letter counts as the pointers advance. Keep the highest frequency seen so far and shrink when the window exceeds that frequency plus `k`.
  The stored frequency can exceed the current window's maximum after shrinking, but a new best length is reached only when an actual window supports it.
- **Time Complexity**: `O(N)` because each pointer advances at most `N` times.
- **Space Complexity**: `O(1)` auxiliary space for 26 uppercase-letter counts.
- **Edge Case Missed on First Attempt**: No failing case was identified. With `k = 0`, the result is the length of the longest run of identical characters.

#### Alternative Solution (v2)

- **Solution File** — [problem_2_longest_repeating_character_replacement_v2.py](./problem_2_longest_repeating_character_replacement_v2.py)
- **Approach** — Count characters in a dictionary and retain the highest frequency reached. When the window length exceeds that frequency plus `k`, move the left pointer once to cancel the latest expansion.
  The retained frequency can exceed the current window's actual maximum. When that happens, the window can keep its previous best length without increasing it using the outdated count.
- **Time Complexity** — `O(N)` expected for `N` characters.
- **Space Complexity** — `O(1)` auxiliary space for the fixed uppercase English alphabet.
- **Edge Case Missed on First Attempt** — No failing case was identified. With `s = "AABC"` and `k = 1`, the best length stays at `3` after the left pointer moves, even though the remaining window `"ABC"` would need two replacements.

### Problem 3: Longest Substring Without Repeating Characters

- **Solution File**: [`problem_3_longest_substring_without_repeating_characters.py`](./problem_3_longest_substring_without_repeating_characters.py)
- **Approach**: Keep the current window's characters in a set. When the next character is already present, remove characters from the left until the earlier occurrence leaves the window.
  Add the new character and record the longest window seen.
- **Time Complexity**: `O(N)` expected because each character enters and leaves the set at most once.
- **Space Complexity**: `O(min(N, A))` auxiliary space for an alphabet of size `A`.
- **Edge Case Missed on First Attempt**: No failing case was identified. An empty string returns `0`, and a string of identical characters returns `1`.

#### Alternative Solution (v2)

- **Solution File** — [problem_3_longest_substring_without_repeating_characters_v2.py](./problem_3_longest_substring_without_repeating_characters_v2.py)
- **Approach** — Use `enumerate` to get each incoming character and its index. When the character is already in the set, remove characters from the left until its earlier occurrence is gone.
  Add the character and update the longest length from the window bounds.
- **Time Complexity** — `O(N)` expected because each character enters and leaves the set at most once.
- **Space Complexity** — `O(min(N, A))` auxiliary space for an alphabet of size `A`.
- **Edge Case Missed on First Attempt** — No failing case was identified. For `"abba"`, the second `"b"` requires removing both the leading `"a"` and the earlier `"b"`. The longest length is `2`.

## Discord Submission Command

```text
/done day14 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/14-oct/problem_1_max_consecutive_ones_iii_v2.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/14-oct/problem_2_longest_repeating_character_replacement_v2.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/14-oct/problem_3_longest_substring_without_repeating_characters_v2.py
```
