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

### Problem 2: Check If a Word Occurs As Prefix of Any Word
- **Solution File**: [`problem_2_check_if_a_word_occurs_as_prefix_of_any_word.py`](./problem_2_check_if_a_word_occurs_as_prefix_of_any_word.py)
- **Approach**:
  Use a fixed-size sliding window of length `k = len(searchWord)` across `sentence` with pointers `l` and `r`, tracking the 1-indexed word count `r_i` whenever `sentence[l]` hits a space. When the window size equals `k`, check whether `sentence[l:r+1] == searchWord` and whether `l` starts at a word boundary (`l == 0` or `sentence[l-1] == ' '`), returning `r_i` on the first match without `s.find()`.
- **Time Complexity**: `O(N * K)` where `N = len(sentence)` and `K = len(searchWord)` (window slice comparison at each step).
- **Space Complexity**: `O(K)` for the temporary substring slice `sentence[l:r+1]`.
- **Edge Case Missed on First Attempt**:
  Ensuring the match is a word *prefix* rather than a substring inside a word by checking `(sentence[l-1] == ' ' or l == 0)`, and guarding against `len(sentence) < len(searchWord)`.

---

### Problem 3: Shortest Beautiful Substring
- **Solution File**: [`problem_3_shortest_beautiful_substring.py`](./problem_3_shortest_beautiful_substring.py)
- **Approach**:
  Sliding window with two pointers `l` and `r` and a count `c` of `'1'`s in the window. Expand right; whenever `c == k`, first skip leading `'0'`s by advancing `l`, then compare the current window `s[l:r+1]` to `ans` — keeping it if shorter or lexicographically smaller on a tie. Then shrink from the left by decrementing `c` and advancing `l` to search for more valid windows.
- **Time Complexity**: `O(N)` where `N = len(s)` (each pointer moves at most `N` steps).
- **Space Complexity**: `O(N)` for the output string `ans` (at most length `N`).
- **Edge Case Missed on First Attempt**:
  Stripping leading `'0'`s inside the `while c == k` loop before recording the window, and tie-breaking on equal-length windows using lexicographic comparison (`curr < ans`).

---

## 💬 Discord Submission Command
```text
/done day28 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/nov/week-4/28-nov/problem_1_longest_word_with_all_prefixes_present.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/nov/week-4/28-nov/problem_2_check_if_a_word_occurs_as_prefix_of_any_word.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/nov/week-4/28-nov/problem_3_shortest_beautiful_substring.py
```

