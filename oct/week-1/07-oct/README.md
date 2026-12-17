# Day 7 · 07-oct (Wed)

**Topic** Array rotation

**DON'T REACH FOR** `nums[k:] + nums[:k]` slice trick. Rotate in-place with three reverses.

## Problems and Solutions

### Problem 1: Rotate Array

- **Solution File** [problem_1_rotate_array.py](problem_1_rotate_array.py)
- **Approach** Reduce `k` modulo the array length. Reverse the entire array, then reverse the first `k` entries and the remaining entries separately. Each reversal swaps elements in place using two pointers.
- **Time Complexity** `O(N)` across the three reversals.
- **Space Complexity** `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** The submitted method returned the list despite the `None` return contract. The saved method mutates the input and returns `None`, including for an empty list, which skips the modulo operation.

### Problem 2: Rotate Array by K Steps (in-place)

Awaiting submission.

### Problem 3: Reverse Array in Groups

- **Solution File** [problem_3_reverse_array_in_groups.py](problem_3_reverse_array_in_groups.py)
- **Approach** Reverse each group of `k` elements in place by swapping from both ends. After the loop, reverse the final group, which may have fewer than `k` elements.
- **Time Complexity** `O(N)` for `N` array elements and positive `k`.
- **Space Complexity** `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** No failing case was identified for positive `k`. For `[1, 2, 3, 4, 5]` with `k = 3`, the final short group is also reversed, giving `[3, 2, 1, 5, 4]`.

## Discord Submission Command

The complete command requires the solution link for Problem 2.

```text
/done day7 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/07-oct/problem_1_rotate_array.py <link_to_problem_2> https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/07-oct/problem_3_reverse_array_in_groups.py
```
