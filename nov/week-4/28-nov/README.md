# Day 28 · 28-nov (Sat)

**Topic**: String + binary search hybrid (uses your own BS)  
**DON'T REACH FOR**: `bisect, s.find().`

---

## 📝 Problems & Solutions

### Problem 1: Longest Word With All Prefixes Present
- **Solution File**: [`problem_1_longest_word_with_all_prefixes_present.py`](./problem_1_longest_word_with_all_prefixes_present.py)
- **Approach**:
  Store all words in a hash set `s` for `O(1)` average prefix lookup. For each word `w` in `words`, iterate through its prefixes `w[0:i+1]` in increasing length order; if a prefix is missing from `s`, break early, otherwise update the best answer `r` when a longer valid prefix is found or when a same-length prefix is lexicographically smaller (`w[0:i+1] < r`).
- **Time Complexity**: `O(N * L^2)` where `N = len(words)` and `L` is the maximum word length (due to slicing `w[0:i+1]` inside the inner loop).
- **Space Complexity**: `O(N * L)` to store all words in the hash set `s`.
- **Edge Case Missed on First Attempt**:
  Tie-breaking on equal length by lexicographical order (`w[0:i+1] < r`), and breaking out of the prefix loop as soon as any prefix is absent so partial invalid words do not continue checking longer prefixes.

---

## 💬 Discord Submission Command
```text
/done day28 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/nov/week-4/28-nov/problem_1_longest_word_with_all_prefixes_present.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/nov/week-4/28-nov/problem_2_check_if_a_word_occurs_as_prefix_of_any_word.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/nov/week-4/28-nov/problem_3_find_smallest_string_with_k_vowels.py
```
