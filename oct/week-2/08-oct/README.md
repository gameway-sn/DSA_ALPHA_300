# Day 8 · 08-oct (Thu)

**Topic**: Two pointers from ends  
**DON'T REACH FOR**: `s == s[::-1]. Write the two-pointer walk.`

---

## 📝 Problems & Solutions

### Problem 1: Valid Palindrome
- **Solution File**: [`problem_1_valid_palindrome.py`](./problem_1_valid_palindrome.py)
- **Approach**:
  Use two pointers `i` and `j` starting at opposite ends of string `s`. Advance inward while skipping non-alphanumeric characters using `.isalnum()`. Compare valid characters in lowercase; if unequal, return `False`. If the pointers cross without conflict, return `True`.
- **Time Complexity**: `O(N)` where `N` is `len(s)`.
- **Space Complexity**: `O(1)` auxiliary space without generating reversed string copies.
- **Edge Case Missed on First Attempt**:
  Strings with only non-alphanumeric characters (e.g. `" "`, `".,"`), where pointers cross without character comparisons and correctly evaluate to `True`.

---

### Problem 2: Reverse String
- **Solution File**: [`problem_2_reverse_string.py`](./problem_2_reverse_string.py)
- **Approach**:
  Use two pointers `i = 0` and `j = len(s) - 1` starting from both ends of `s`. While `i < j`, swap `s[i]` and `s[j]` using a temporary variable `temp`, then move `i` forward and `j` backward to reverse the list in-place.
- **Time Complexity**: `O(N)` where `N` is the length of `s`.
- **Space Complexity**: `O(1)` auxiliary space (in-place swaps).
- **Edge Case Missed on First Attempt**:
  Single-character or empty list (`len(s) <= 1`), where `i < j` is immediately `False` and no swaps are performed.

---

### Problem 3: Reverse Vowels of a String
- **Solution File**: [`problem_3_reverse_vowels_of_a_string.py`](./problem_3_reverse_vowels_of_a_string.py)
- **Approach**:
  Convert `s` to a list of characters and use two pointers `i` and `j` from opposite ends with a vowel set `v = {'a', 'e', 'i', 'o', 'u'}`. Advance `i` forward and `j` backward when pointing at non-vowels; when both point to vowels (checked via `.lower()`), swap them and move both pointers inward, then join back into a string.
- **Time Complexity**: `O(N)` where `N` is the length of `s`.
- **Space Complexity**: `O(N)` for converting the immutable string `s` to a character list.
- **Edge Case Missed on First Attempt**:
  Uppercase vowels (e.g., `'A'`, `'E'`) handled via `.lower()`, and ensuring `i < j` is checked before swapping when pointers advance in the same iteration.

#### Alternative Solution (v2)
- **Solution File**: [`problem_3_reverse_vowels_of_a_string_v2.py`](./problem_3_reverse_vowels_of_a_string_v2.py)
- **Approach**:
  Use nested `while i < j` loops to skip non-vowels from both ends before swapping `s[i]` and `s[j]`. This guarantees both pointers land on valid vowels (or cross) before any swap is attempted.
- **Time Complexity**: `O(N)` where `N` is the length of `s`.
- **Space Complexity**: `O(N)` for converting `s` to a character list.
- **Edge Case Missed on First Attempt**:
  Guarding the swap with `if i < j:` after the inner `while` loops prevents an extra swap when pointers meet or cross on strings with no/odd vowels.

---

## 💬 Discord Submission Command
```text
/done day8 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/08-oct/problem_1_valid_palindrome.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/08-oct/problem_2_reverse_string.py https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-2/08-oct/problem_3_reverse_vowels_of_a_string.py
```

