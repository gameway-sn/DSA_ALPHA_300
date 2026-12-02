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

---

## 💬 Discord Submission Command
```text
/done day9 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/09-oct/problem_1_move_zeroes.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/09-oct/problem_2_remove_duplicates_from_sorted_array.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/09-oct/problem_3_remove_element.py
```
