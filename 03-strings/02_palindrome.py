# ============================================================
# File: 02_palindrome.py
# Topic: Check if a string is palindrome
# ============================================================

def is_palindrome(s):
    s = s.lower()               # ignore case
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

print(is_palindrome("madam"))     # True
print(is_palindrome("hello"))     # False
print(is_palindrome("Racecar"))   # True


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain how to check if a string is palindrome using two pointers.
Use the code in 02_palindrome.py.

Also explain:
1. Why do we convert the string to lowercase?
2. Can we solve this using recursion?
3. How to check palindrome while ignoring spaces and special characters?
4. Time and space complexity
5. 3 similar problems
"""
************************************************************************************************************************************************************************************************************
************************************************************************************************************************************************************************************************************  
Topic: Check Whether a String Is a Palindrome

 1. Explain How to Check If a String Is a Palindrome Using Two Pointers

A **palindrome** is a word or string that reads the same forward and backward.

Examples:
- `madam` → Palindrome
- `racecar` → Palindrome
- `hello` → Not a Palindrome

We can use the **Two Pointer Technique** to check whether a string is a palindrome.

### Approach (Two Pointers)

- First, convert the string into lowercase using `lower()`.
- Initialize two pointers:
  - `left = 0` (first character)
  - `right = len(s) - 1` (last character)
- Compare the characters at both positions.
- If they are different, return `False`.
- If they are equal, move the left pointer forward and the right pointer backward.
- If all characters match, return `True`.

### Python Code

```python
def is_palindrome(s):
    s = s.lower()          # Ignore case
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False

        left += 1
        right -= 1

    return True


print(is_palindrome("madam"))
print(is_palindrome("hello"))
print(is_palindrome("Racecar"))
```

**Output:**
```text
True
False
True
```
************************************************************************************************************************************************************************************************************
2. Why Do We Convert the String to Lowercase?

We convert the string into lowercase using `lower()` to make the palindrome comparison case-insensitive.

This means uppercase and lowercase letters are treated as the same character.

**Example:**

```python
s = "Racecar"

print(s.lower())
```

**Output:**
```text
racecar
```

Without converting to lowercase, `Racecar` would not be identified as a palindrome because `R` and `r` are different characters in Python.

**Key Point:** Using `lower()` helps us ignore case differences while checking a palindrome.
************************************************************************************************************************************************************************************************************
 3. Can We Solve This Using Recursion?

Yes. We can also check whether a string is a palindrome using **Recursion**.

Recursion is a technique in which a function calls itself to solve a smaller part of a problem.

### Python Code

```python
def is_palindrome(s):
    s = s.lower()

    if len(s) <= 1:
        return True

    if s[0] != s[-1]:
        return False

    return is_palindrome(s[1:-1])


print(is_palindrome("madam"))
print(is_palindrome("hello"))
print(is_palindrome("racecar"))
```

**Output:**
```text
True
False
True
```

### Explanation

1. Convert the string to lowercase.
2. If the string contains zero or one character, return `True`.
3. Compare the first and last characters.
4. If they are different, return `False`.
5. Otherwise, recursively check the remaining substring.
6. If all characters match, return `True`.
************************************************************************************************************************************************************************************************************
 4. How to Check a Palindrome While Ignoring Spaces and Special Characters?

Sometimes strings contain spaces, punctuation marks, and special characters.

We can use `isalnum()` to keep only letters and numbers and ignore spaces and special characters.

### Python Code

```python
def is_palindrome(s):
    s = ''.join(ch.lower() for ch in s if ch.isalnum())

    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False

        left += 1
        right -= 1

    return True


print(is_palindrome("A man, a plan, a canal: Panama"))
print(is_palindrome("hello"))
```

**Output:**
```text
True
False
```

### Explanation

- `isalnum()` checks whether a character is a letter or number.
- `lower()` converts characters into lowercase.
- `join()` combines the filtered characters into a new string.
- Two pointers compare characters from both ends.
************************************************************************************************************************************************************************************************************
 5. Time and Space Complexity

### Two Pointer Approach

**Time Complexity: O(n)**

- We compare characters from both ends.
- Each character is checked at most once.
- Therefore, time complexity is O(n).

**Space Complexity: O(1)**

- We use only two pointers.
- No additional data structure is required.
- Therefore, auxiliary space complexity is O(1).

### Recursive Approach

**Time Complexity: O(n)**

- Each recursive call checks one pair of characters.
- Therefore, time complexity is O(n).

**Space Complexity: O(n)**

- Recursive function calls use the call stack.
- Therefore, auxiliary space complexity is O(n).
************************************************************************************************************************************************************************************************************
 6. Three Similar Problems

### Problem 1: Reverse a String

Write a Python program to reverse a given string.

```python
s = "python"

reverse = s[::-1]

print("Reversed string:", reverse)
```

**Output:**
```text
Reversed string: nohtyp
```

### Problem 2: Valid Anagram

Two strings are anagrams if they contain the same characters with the same frequency, but in a different order.

```python
s1 = "listen"
s2 = "silent"

if sorted(s1) == sorted(s2):
    print("Anagram")
else:
    print("Not an Anagram")
```

**Output:**
```text
Anagram
```

### Problem 3: Count Vowels in a String

Write a Python program to count the number of vowels in a string.

```python
s = "programming"
count = 0

for ch in s:
    if ch.lower() in "aeiou":
        count += 1

print("Number of vowels:", count)
```

**Output:**
```text
Number of vowels: 3
```

## Conclusion

Checking whether a string is a palindrome is a common string-based DSA problem.

The Two Pointer Technique provides an efficient solution with O(n) time complexity and O(1) auxiliary space.

Understanding this problem helps improve logical thinking and prepares us for technical coding interviews.
************************************************************************************************************************************************************************************************************
************************************************************************************************************************************************************************************************************
