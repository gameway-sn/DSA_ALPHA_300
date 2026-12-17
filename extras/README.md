# Extra Problems

## Subarray Sum Equals K

- **Solution** [subarray_sum_equals_k.py](subarray_sum_equals_k.py)
- **Approach** Track the running prefix sum and the frequencies of earlier prefix sums. For each element, add the frequency of `prefix - k` to the count before recording the current prefix.
- **Time complexity** `O(N)` on average for one pass with dictionary lookups.
- **Space complexity** `O(N)` auxiliary space for the prefix frequencies.
- **Edge case** Starting with `{0: 1}` counts subarrays that begin at index zero. For `[0, 0]` with `k = 0`, the result is `3`.
