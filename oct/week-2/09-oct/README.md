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

---

## 💬 Discord Submission Command
```text
/done day9 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/09-oct/problem_1_move_zeroes.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/09-oct/problem_2_remove_duplicates_from_sorted_array.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/09-oct/problem_3_remove_element.py
```

