# Day 13 · 13-oct (Tue)

**Topic**: Sliding window + hashmap

**DON'T REACH FOR**: `Counter` inside the loop. Maintain the window dictionary incrementally.

## Problems & Solutions

### Problem 1: Contains Duplicate II

- **Solution File**: [`problem_1_contains_duplicate_ii.py`](./problem_1_contains_duplicate_ii.py)
- **Approach**: Store the most recent index for each value in a dictionary. A repeated value qualifies if its previous index is within distance `k`.
  Update the index after each check so future occurrences are compared with the closest previous one.
- **Time Complexity**: `O(N)` expected for `N` values.
- **Space Complexity**: `O(N)` auxiliary space in the worst case.
- **Edge Case Missed on First Attempt**: No failing case was identified. In `[1, 2, 3, 1, 1]` with `k = 1`, updating the index after the first distant repeat lets the final pair qualify.

#### Alternative Solution (v2)

- **Solution File**: [`problem_1_contains_duplicate_ii_v2.py`](./problem_1_contains_duplicate_ii_v2.py)
- **Approach**: Keep the latest index of each value in a dictionary. For a repeated value, test whether the absolute difference between the stored and current indices is at most `k`.
  If the pair is too far apart, record the current index so the next occurrence is checked against the closest prior one.
- **Time Complexity**: `O(N)` expected.
- **Space Complexity**: `O(N)` auxiliary space in the worst case.
- **Edge Case Missed on First Attempt**: No failing case was identified. With `k = 0`, equal values at distinct indices never qualify.

#### Alternative Solution (v3)

- **Solution File** — [problem_1_contains_duplicate_ii_v3.py](./problem_1_contains_duplicate_ii_v3.py)
- **Approach** — Keep a set of previous values within distance `k` of the current index.
  Evict the leftmost value when it falls out of range, then check the current value before inserting it.
- **Time Complexity** — `O(N)` expected for `N` input values.
- **Space Complexity** — `O(min(N, k + 1))` auxiliary space for the set.
- **Edge Case Missed on First Attempt** — No failing case was identified. With `[1, 2, 1]`, a distance of `2` qualifies when `k = 2`. When `k = 1`, the first `1` is evicted before the check.

### Problem 2: Find All Anagrams in a String

- **Solution File**: [`problem_2_find_all_anagrams_in_a_string.py`](./problem_2_find_all_anagrams_in_a_string.py)
- **Approach**: Count the pattern letters in a 26-slot array. Maintain a second array for the current window by adding the incoming letter and removing the outgoing letter.
  Record the starting index when a full window has the same counts as the pattern.
- **Time Complexity**: `O(len(s) + len(p))` because each comparison checks at most 26 counts.
- **Space Complexity**: `O(1)` auxiliary space excluding the returned indices.
- **Edge Case Missed on First Attempt**: No failing case was identified. If the pattern is longer than the source, no full window forms and the method returns an empty list.

### Problem 3: Permutation in String

- **Solution File**: [`problem_3_permutation_in_string.py`](./problem_3_permutation_in_string.py)
- **Approach**: Count the letters in `s1` and maintain a second frequency array for the current window in `s2`.
  Add incoming letters, remove outgoing letters, and return `True` as soon as a full window matches the pattern's counts.
- **Time Complexity**: `O(len(s1) + len(s2))` because each comparison checks at most 26 counts.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No failing case was identified for the supported inputs. When `s1` is longer than `s2`, no full window forms and the method returns `False`.

#### Alternative Solution (v2)

- **Solution File** — [problem_3_permutation_in_string_v2.py](./problem_3_permutation_in_string_v2.py)
- **Approach** — Count the letters in `s1` and maintain a dictionary of letter counts for a window of length `len(s1)` in `s2`.
  Delete counts that reach zero and return `True` when the two dictionaries match.
- **Time Complexity** — `O(len(s1) + len(s2))` because each dictionary comparison checks at most 26 entries for lowercase English letters.
- **Space Complexity** — `O(1)` auxiliary space for the fixed alphabet.
- **Edge Case Missed on First Attempt** — No failing case was identified. For `s1 = "ab"` and `s2 = "cba"`, deleting the zero count for `c` lets the final window match.

## Discord Submission Command

```text
/done day13 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/13-oct/problem_1_contains_duplicate_ii_v3.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/13-oct/problem_2_find_all_anagrams_in_a_string.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/13-oct/problem_3_permutation_in_string_v2.py
```
