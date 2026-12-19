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

## Contiguous Array

- **Solution** [contiguous_array.py](contiguous_array.py)
- **Approach** Track the difference between the counts of ones and zeros. If a balance repeats, the subarray between those indices contains equal counts. Store the earliest index for each balance to maximize the length.
- **Time complexity** `O(N)` on average for one pass with dictionary lookups.
- **Space complexity** `O(N)` auxiliary space for the earliest-index dictionary.
- **Edge case** The initial entry `{0: -1}` handles balanced subarrays that start at index zero. For `[0, 1]`, the result is `2`.

## Remove Duplicates from Sorted Array II

- **Solution** [remove_duplicates_from_sorted_array_ii.py](remove_duplicates_from_sorted_array_ii.py)
- **Approach** Scan the sorted array and count consecutive copies of each value. Write the first two copies of each run into the retained prefix and return its length.
- **Time complexity** `O(N)` for one pass.
- **Space complexity** `O(1)` auxiliary space.
- **Edge case** An empty array returns `0` before the read and write indices are initialized. A run such as `[1, 1, 1]` retains two values.

## Kth Smallest Element

- **Solution** [kth_smallest_element.py](kth_smallest_element.py)
- **Approach** Run the first `k` passes of selection sort in place. Each pass moves the smallest remaining element into the next position, so the single value at index `k - 1` is the answer for `1 <= k <= N`.
- **Time complexity** `O(N * k)` for `N` input elements.
- **Space complexity** `O(1)` auxiliary space.
- **Edge case** Repeated values occupy separate ranks. For `[3, 1, 1, 2]` with `k = 2`, the result is `1`.
