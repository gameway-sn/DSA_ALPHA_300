# Day 9 · 09-oct (Fri)

**Topic**: Two pointers same direction (read + write)  
**DON'T REACH FOR**: `list(set(nums)), filter(). The lesson is the in-place read-write idiom.`

---

## 📝 Problems & Solutions

### Problem 1: Move Zeroes
- **Solution File**: [`problem_1_move_zeroes.py`](./problem_1_move_zeroes.py)
- **Approach**:
  Use two same-direction pointers: `i` (write pointer tracking the leftmost `0`) and `j` (read pointer scanning `nums`). Advance `i` past non-zero elements while `i < j`; whenever `nums[i] == 0` and `nums[j] != 0`, swap them in-place and increment `i`.
- **Time Complexity**: `O(N)` where `N` is the length of `nums` (both `i` and `j` move forward at most `N` times).
- **Space Complexity**: `O(1)` auxiliary space (in-place swaps).
- **Edge Case Missed on First Attempt**:
  Arrays with no zeroes (e.g., `[1, 2, 3]`) or all zeroes (e.g., `[0, 0]`), where `i < j` prevents `i` from overshooting `j` and `nums[j] != 0` avoids unnecessary swaps.

#### Alternative Solution (v2)
- **Solution File**: [`problem_1_move_zeroes_v2.py`](./problem_1_move_zeroes_v2.py)
- **Approach**:
  Simplified read-write two-pointer idiom: `i` tracks the next write position for non-zero elements, and `j` scans `nums`. Whenever `nums[j] != 0`, swap `nums[i]` and `nums[j]` and increment `i`—eliminating the inner `while` loop and redundant `nums[i]` checks.
- **Time Complexity**: `O(N)` where `N` is the length of `nums` (single pass).
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**:
  Avoids accessing `nums[i]` before bounds checking and handles all-zero or no-zero arrays in a single clean pass.


#### Alternative Solution (v3)

- **Solution File** [problem_1_move_zeroes_v3.py](problem_1_move_zeroes_v3.py)
- **Approach** Read the array from left to right and copy each nonzero value to the next write position. Fill the remaining positions with zeros after the scan.
- **Time Complexity** `O(N)` for the scan and zero fill.
- **Space Complexity** `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** The submitted method returned the list. This version returns `None` for every input, including an empty list.

---

### Problem 2: Remove Duplicates from Sorted Array
- **Solution File**: [`problem_2_remove_duplicates_from_sorted_array.py`](./problem_2_remove_duplicates_from_sorted_array.py)
- **Approach**:
  Use two same-direction pointers starting at index `1`: write pointer `i` and read pointer `j`. Since `nums` is sorted, whenever `nums[j] != nums[i - 1]`, a new unique value is found—write it to `nums[i]` and increment `i`. Return `i` as the count of unique elements.
- **Time Complexity**: `O(N)` where `N` is the length of `nums` (single pass).
- **Space Complexity**: `O(1)` auxiliary space (in-place modification).
- **Edge Case Missed on First Attempt**:
  Single-element array (`len(nums) == 1`), where `range(1, 1)` is empty and `i = 1` is returned directly.

---

### Problem 3: Remove Element
- **Solution File**: [`problem_3_remove_element.py`](./problem_3_remove_element.py)
- **Approach**: Scan `nums` with `j` and use `i` as the next write position. Each time `nums[j]` differs from `val`, swap it into position `i` and advance `i`. Return `i` as the length of the retained prefix.
- **Time Complexity**: `O(N)` for a single pass over `nums`.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No earlier attempt was supplied. If every element equals `val`, `i` stays at zero and the retained prefix is empty.


#### Alternative Solution (v2)

- **Solution File** [problem_3_remove_element_v2.py](problem_3_remove_element_v2.py)
- **Approach** Scan with a read index and copy each value that differs from `val` to the next write position. Return the write index as the length of the retained prefix.
- **Time Complexity** `O(N)` for one pass.
- **Space Complexity** `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** No failing case was identified. If every value equals `val`, the write index stays at zero.

---

## 💬 Discord Submission Command
```text
/done day9 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/09-oct/problem_1_move_zeroes_v3.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/09-oct/problem_2_remove_duplicates_from_sorted_array.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/09-oct/problem_3_remove_element_v2.py
```

