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

Awaiting submission.

## Discord Submission Command

The complete command requires solution links for Problems 2 and 3.

```text
/done day7 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-1/07-oct/problem_1_rotate_array.py <link_to_problem_2> <link_to_problem_3>
```
