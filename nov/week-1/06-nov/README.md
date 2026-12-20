# Day 6 · 06-nov (Fri)

**Topic**: Palindrome variants  
**DON'T REACH FOR**: `s[::-1], reversed(). Build your own reverse (same as Oct Day 9).`

---

## 📝 Problems & Solutions

### Problem 1: Valid Palindrome II (allow 1 deletion)
- **Solution File**: [`problem_1_valid_palindrome_ii_allow_1_deletion.py`](./problem_1_valid_palindrome_ii_allow_1_deletion.py)
- **Approach**:
  Traverse with two pointers `i` and `j` moving inward from both ends. Upon the first character mismatch (`s[i] != s[j]`), check whether removing the left character (`s[i+1 : j+1]`) or the right character (`s[i:j]`) forms a palindrome. The helper palindrome check uses a two-pointer walk instead of `s[::-1]`.
- **Time Complexity**: `O(N)` where `N` is `len(s)`.
- **Space Complexity**: `O(N)` for slice allocation during the one allowed deletion check.
- **Edge Case Missed on First Attempt**:
  Asymmetric mismatch cases where deleting one branch fails while the alternate branch succeeds (e.g., `"abca"` vs `"cupuufxoohdfpgjdmysgvhmvffcnqxjjxqncffvmhvgsymdjgpfdhooxfuupuc"`).

---

#### Alternative Solution (v2)

- **Solution File** — [problem_1_valid_palindrome_ii_allow_1_deletion_v2.py](./problem_1_valid_palindrome_ii_allow_1_deletion_v2.py)
- **Approach** — Compare characters from both ends. At the first mismatch, check the ranges formed by skipping the left character or the right character.
  Pass index bounds to the helper so both checks read directly from the original string.
- **Time Complexity** — `O(N)` for a string of length `N`.
- **Space Complexity** — `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** — In `"aab"`, skipping the left character leaves `"ab"`, while skipping the right character leaves `"aa"`. The right-side check makes the result true.

---

### Problem 2: Longest Palindrome (count chars)
- **Solution File**: [`problem_2_longest_palindrome_count_chars.py`](./problem_2_longest_palindrome_count_chars.py)
- **Approach**:
  Count character frequencies in `s` manually via a hash dictionary. Sum up all even counts and the even component (`v - 1`) of any odd counts. If any character appears an odd number of times, place one odd character at the center of the palindrome by adding 1 to the final length.
- **Time Complexity**: `O(N)` where `N` is `len(s)`.
- **Space Complexity**: `O(1)` auxiliary space (at most 52 English letters).
- **Edge Case Missed on First Attempt**:
  Strings where all characters have odd frequencies (e.g., `"aaaaa"` yielding full length 5, or all unique characters `"abc"` yielding length 1).

#### Alternative Solution (v2)

- **Solution File** — [problem_2_longest_palindrome_count_chars_v2.py](./problem_2_longest_palindrome_count_chars_v2.py)
- **Approach** — Count each character, then add the largest even contribution from every frequency.
  Count the odd frequencies and add one center character if at least one odd frequency exists.
- **Time Complexity** — `O(N)` expected for a string of length `N`.
- **Space Complexity** — `O(1)` auxiliary space for the fixed alphabet of 52 English letters.
- **Edge Case Missed on First Attempt** — For `"aaabbc"`, the pairs contribute four characters. Although two frequencies are odd, only one leftover character fits at the center, so the result is `5`.

---

### Problem 3: Palindrome Permutation
- **Solution File**: [`problem_3_palindrome_permutation.py`](./problem_3_palindrome_permutation.py)
- **Approach**:
  Extract character frequencies into hash map `hm`, partitioning characters into half-counts for the prefix and tracking odd central characters. Permute the prefix characters, attach the odd central character when present, and mirror the prefix using a custom manual two-pointer reversal function `mir` without using `[::-1]`.
- **Time Complexity**: $O(K! \cdot K)$ where $K$ is the number of half-characters permuted.
- **Space Complexity**: $O(K! \cdot K)$ to store permutations and mirrored outputs.
- **Edge Case Missed on First Attempt**:
  Strings with more than one odd-frequency character which cannot form any valid palindrome permutations, and deduplicating permutations when multi-count identical characters are permuted.

#### Alternative Solution (v2)
- **Solution File**: [`problem_3_palindrome_permutation_v2.py`](./problem_3_palindrome_permutation_v2.py)
- **Approach**:
  Extract character frequencies using `Counter` and build the prefix half-array. Immediately reject inputs with $> 1$ odd-frequency characters by returning `[]`. Generate deduplicated permutations of the half-array via `set(permutations(half))` and form full palindromes by sandwiching the odd character between the prefix and its reversed slice `left[::-1]`, returning the lexicographically sorted result list.
- **Time Complexity**: $O(K! \cdot K + M \log M)$ where $K$ is the number of half-characters and $M$ is the number of unique palindromic permutations.
- **Space Complexity**: $O(M \cdot N)$ where $N$ is `len(s)` and $M$ is the number of palindromes.
- **Edge Case Missed on First Attempt**:
  Early termination when `len(odd) > 1` (impossible to form any palindrome) and using `set` to eliminate duplicate permutations arising from repeated characters.

---

## 💬 Discord Submission Command
```text
/done day6 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/nov/week-1/06-nov/problem_1_valid_palindrome_ii_allow_1_deletion_v2.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/nov/week-1/06-nov/problem_2_longest_palindrome_count_chars_v2.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/nov/week-1/06-nov/problem_3_palindrome_permutation.py
```
