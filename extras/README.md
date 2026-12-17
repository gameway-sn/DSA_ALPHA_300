# Extra Problems

## Subarray Sum Equals K

- **Solution** [subarray_sum_equals_k.py](subarray_sum_equals_k.py)
- **Approach** Track the running prefix sum and the frequencies of earlier prefix sums. For each element, add the frequency of `prefix - k` to the count before recording the current prefix.
- **Time complexity** `O(N)` on average for one pass with dictionary lookups.
- **Space complexity** `O(N)` auxiliary space for the prefix frequencies.
- **Edge case** Starting with `{0: 1}` counts subarrays that begin at index zero. For `[0, 0]` with `k = 0`, the result is `3`.

## Subarray Sums Divisible by K

- **Solution** [subarray_sums_divisible_by_k.py](subarray_sums_divisible_by_k.py)
- **Approach** Track the remainder of each prefix sum modulo `k`. Two prefixes with the same remainder enclose a subarray whose sum is divisible by `k`. Add the number of earlier matching remainders before recording the current one.
- **Time complexity** `O(N)) on average for one pass with dictionary lookups.
- **Space complexity** `O(min(N + 1, K))` auxiliary space for the remainder frequencies, with positive `K`.
- **Edge case** For `[-1, 1]` with `k = 5`, the result is `1`. Python's modulo handles the negative prefix, and the initial zero remainder counts the subarray that starts at index zero.
