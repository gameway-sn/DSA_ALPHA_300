# Day 5 · 05-oct (Mon)

**Topic**: Set membership + missing  
**DON'T REACH FOR**: `set operations (& | -). Walk the arrays manually.`

---

## 📝 Problems & Solutions

### Problem 1: Intersection of Two Arrays
- **Solution File**: [`problem_1_intersection_of_two_arrays.py`](./problem_1_intersection_of_two_arrays.py)
- **Approach**:
  Deduplicate both input arrays into hash sets `num1` and `num2` for $O(1)$ membership checks. Repeatedly pop elements from `num2` and check membership in `num1`; upon match, append to result `r` and remove from `num1` to prevent duplicates without using built-in set intersection operators (`&`).
- **Time Complexity**: `O(N + M)` where `N = len(nums1)` and `M = len(nums2)`.
- **Space Complexity**: `O(N + M)` to hold the sets for `nums1` and `nums2`.
- **Edge Case Missed on First Attempt**:
  Inputs containing duplicate numbers (e.g., `nums1 = [4, 9, 5]`, `nums2 = [9, 4, 9, 8, 4]`), which are deduplicated by the set construction and removal on hit.

#### Alternative Solution (v2)
- **Solution File**: [`problem_1_intersection_of_two_arrays_v2.py`](./problem_1_intersection_of_two_arrays_v2.py)
- **Approach**:
  Convert `nums1` and `nums2` into sets `s1` and `s2`, then pop elements from `s1` and append any element present in `s2` to `r`. Because `s1.pop()` removes each visited element, no explicit `.remove()` from `s2` is needed to guarantee unique results.
- **Time Complexity**: `O(N + M)` where `N = len(nums1)` and `M = len(nums2)`.
- **Space Complexity**: `O(N + M)` for the two sets.
- **Edge Case Missed on First Attempt**:
  Empty input arrays (`nums1 = []` or `nums2 = []`), where `while s1:` exits immediately or no membership checks succeed, returning `[]`.


#### Alternative Solution (v3)

- **Solution File**: [`problem_1_intersection_of_two_arrays_v3.py`](./problem_1_intersection_of_two_arrays_v3.py)
- **Approach**:
  Build a set from each input to deduplicate values.
  Iterate through the second set and append each value found in the first set.
- **Time Complexity**: `O(N + M)` on average for arrays of lengths `N` and `M`.
- **Space Complexity**: `O(N + M)` auxiliary space in the worst case for the two sets.
- **Edge Case Missed on First Attempt**: No failing case was identified. Repeated values in both arrays appear only once in the result.

---

### Problem 2: Missing Number
- **Solution File**: [`problem_2_missing_number.py`](./problem_2_missing_number.py)
- **Approach**:
  Use Gauss's summation formula `e_sum = n * (n + 1) // 2` to compute the expected sum of integers from `0` to `n`, subtract the actual sum `a_sum` of `nums`, and return the difference as the missing number.
- **Time Complexity**: `O(N)` where `N` is the length of `nums` (single pass to compute `sum(nums)`).
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**:
  When `0` is the missing number (e.g., `nums = [1, 2]`), the expected sum minus actual sum still equals `0`; also when `n` itself is missing (e.g., `nums = [0, 1]`), `e_sum - a_sum` yields `2`.


#### Alternative Solution (v2)

- **Solution File**: [`problem_2_missing_number_v2.py`](./problem_2_missing_number_v2.py)
- **Approach**:
  XOR each input value with its one-based index to combine the input with the expected values from `1` through `len(nums)`.
  Matching values cancel. Since XOR with `0` has no effect, the accumulator gives the missing number even when it is `0`.
- **Time Complexity**: `O(N)` for one pass over `nums`.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No failing case was identified. When `0` is missing, every positive value cancels and the result is `0`.

---

### Problem 3: Find All Numbers Disappeared in an Array
- **Solution File**: [`problem_3_find_all_numbers_disappeared_in_an_array.py`](./problem_3_find_all_numbers_disappeared_in_an_array.py)
- **Approach**:
  Use in-place negative sign marking on `nums`. In the first pass, map each value `abs(nums[i])` to index `cur = abs(nums[i]) - 1` and negate `nums[cur]` if it is still positive. In the second pass, any index `i` where `nums[i] > 0` indicates that `i + 1` was never seen in the array.
- **Time Complexity**: `O(N)` where `N` is the length of `nums` (two linear passes).
- **Space Complexity**: `O(1)` auxiliary space (excluding the output list `r`).
- **Edge Case Missed on First Attempt**:
  Using `abs(nums[i])` when reading values in the first pass, because earlier elements may have already negated `nums[i]`, and guarding with `if nums[cur] > 0` so duplicates do not double-negate a marked index back to positive.


#### Alternative Solution (v2)

- **Solution File**: [`problem_3_find_all_numbers_disappeared_in_an_array_v2.py`](./problem_3_find_all_numbers_disappeared_in_an_array_v2.py)
- **Approach**:
  For every value, use its absolute value minus one as an index and force the entry there to be negative.
  Scan the marked array and return the one-based indices of the entries that are still positive.
- **Time Complexity**: `O(N)` for two passes over `nums`.
- **Space Complexity**: `O(1)` auxiliary space excluding the result list. The marking pass modifies `nums` in place.
- **Edge Case Missed on First Attempt**: No failing case was identified. Repeated values keep the corresponding entry negative because each mark uses its absolute value.

---

## 💬 Discord Submission Command
```text
/done day5 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/05-oct/problem_1_intersection_of_two_arrays_v3.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/05-oct/problem_2_missing_number_v2.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/05-oct/problem_3_find_all_numbers_disappeared_in_an_array_v2.py
```

