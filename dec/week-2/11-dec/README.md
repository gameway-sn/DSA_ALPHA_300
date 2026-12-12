# Day 11 · 11-dec (Fri)

**Topic**: DLL two-pointer (echo of Oct Day 8 palindrome on arrays)

**DON'T REACH FOR**: No array conversion. Use head + tail pointers.

## Problems & Solutions

### Problem 1: Palindrome Doubly Linked List

- **Solution File**: [problem_1_palindrome_doubly_linked_list.py](./problem_1_palindrome_doubly_linked_list.py)
- **Approach**: Walk from the head to find the tail. Compare values from both ends and move inward using `next` and `prev`. The final comparison checks the middle pair for even-length lists.
- **Time Complexity**: `O(N)` to find the tail and compare the pairs.
- **Space Complexity**: `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt**: No earlier attempt was supplied. A two-node list skips the loop, so the final comparison must check both values.

### Problem 2: Find Pairs with Given Sum in Sorted DLL

- **Solution File**: [problem_2_find_pairs_with_given_sum_in_sorted_dll.py](./problem_2_find_pairs_with_given_sum_in_sorted_dll.py)
- **Approach**: Find the tail and compare sums from both ends of the sorted list. Advance the left pointer when the sum is too small, retreat the right pointer when it is too large, and move both after recording a match. Stop when the pointers meet or cross.
- **Time Complexity**: `O(N)` to find the tail and scan for pairs.
- **Space Complexity**: `O(1)` auxiliary space and `O(K)` for the `K` returned pairs.
- **Edge Case Missed on First Attempt**: No earlier attempt was supplied. When two adjacent nodes form a pair, moving both pointers makes them cross, so the scan must stop before counting the pair again.

### Problem 3: Find Triplet with Given Sum in Sorted DLL

Solution pending.

## Discord Submission Command

Complete this command once problem 3 has been submitted.

```text
/done day11 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-2/11-dec/problem_1_palindrome_doubly_linked_list.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/dec/week-2/11-dec/problem_2_find_pairs_with_given_sum_in_sorted_dll.py <problem_3_link>
```
