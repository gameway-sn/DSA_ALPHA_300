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

### Problem 2: Find All Anagrams in a String

Awaiting submission.

### Problem 3: Permutation in String

Awaiting submission.

## Discord Submission Command

Use this command once all three solution files are published.

```text
/done day13 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/13-oct/problem_1_contains_duplicate_ii.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/13-oct/problem_2_find_all_anagrams_in_a_string.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/13-oct/problem_3_permutation_in_string.py
```
