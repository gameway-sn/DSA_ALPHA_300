# Day 22 · 22-oct (Thu)

**Topic**: Classic binary search  
**DON'T REACH FOR**: `bisect, bisect_left, bisect_right. Write lo + (hi-lo)//2 by hand.`

---

## 📝 Problems & Solutions

### Problem 1: Binary Search
- **Solution File**: [`problem_1_binary_search.py`](./problem_1_binary_search.py)
- **Approach**:
  Maintain two boundary pointers `l = 0` and `h = len(nums) - 1`. Compute mid without built-in helpers, inspect `nums[m]`, and bisect the search space by shifting either `l = m + 1` or `h = m - 1` until the target is found or search space is exhausted.
- **Time Complexity**: `O(log N)`
- **Space Complexity**: `O(1)`
- **Edge Case Missed on First Attempt**:
  Single-element arrays `nums = [5]` with `target = 5` (found immediately) or `target = 2` (loop terminates and returns `-1`).

---

#### Alternative Solution (v2)

- **Solution File** — [problem_1_binary_search_v2.py](./problem_1_binary_search_v2.py)
- **Approach** — Search a closed interval using `low + (high - low) // 2` for the midpoint. Compare the middle value to the target and discard the half that cannot contain it.
  Return the matching index or `-1` once the bounds cross.
- **Time Complexity** — `O(log N)`.
- **Space Complexity** — `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** — An empty list starts with `high = -1` and returns `-1` without indexing the list.

---

### Problem 2: Search Insert Position
- **Solution File**: [`problem_2_search_insert_position.py`](./problem_2_search_insert_position.py)
- **Approach**:
  Apply binary search over the sorted array. If target equals `nums[m]`, return `m`. When search boundaries cross (`l > h`), pointer `l` naturally points to the correct insertion rank index for target.
- **Time Complexity**: `O(log N)`
- **Space Complexity**: `O(1)`
- **Edge Case Missed on First Attempt**:
  Target strictly smaller than the first element (returns `0`) or strictly greater than the last element (returns `len(nums)`).

---

#### Alternative Solution (v2)

- **Solution File** — [problem_2_search_insert_position_v2.py](./problem_2_search_insert_position_v2.py)
- **Approach** — Search the half-open interval `[l, h)` and return immediately on a match.
  If the interval becomes empty, the two bounds meet at the insertion index.
- **Time Complexity** — `O(log N)`.
- **Space Complexity** — `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** — The empty list starts with both bounds at zero and returns `0` without indexing the list.

---

### Problem 3: First Bad Version
- **Solution File**: [`problem_3_first_bad_version.py`](./problem_3_first_bad_version.py)
- **Approach**:
  Binary search on the version range `[1, n]`. If version `m` is bad, the earliest failure lies in `[l, m]` so set `h = m`; if good, it lies strictly in `[m + 1, h]` so set `l = m + 1`. Loop terminates when `l == h`.
- **Time Complexity**: `O(log N)`
- **Space Complexity**: `O(1)`
- **Edge Case Missed on First Attempt**:
  Setting `h = m - 1` instead of `h = m` when `m` is bad could skip the first bad version if `m` itself was the answer.

---

#### Alternative Solution (v2)

- **Solution File** — [problem_3_first_bad_version_v2.py](./problem_3_first_bad_version_v2.py)
- **Approach** — Search the valid version range `[1, n]`. A bad midpoint becomes the upper bound. A good midpoint moves the lower bound to the next version.
  Return the upper bound when both bounds meet at the first bad version.
- **Time Complexity** — `O(log N)` API calls.
- **Space Complexity** — `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** — Starting at version `0` can call the API with an invalid version. With `n = 1`, starting at `1` returns `1` without an API call.

## 💬 Discord Submission Command
```text
/done day22 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-4/22-oct/problem_1_binary_search_v2.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-4/22-oct/problem_2_search_insert_position_v2.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-4/22-oct/problem_3_first_bad_version_v2.py
```
