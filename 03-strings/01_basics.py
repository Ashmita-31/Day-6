# ============================================================
# File: 01_basics.py
# Topic: Basic string operations
# ============================================================

s = "hello world"

print(s[0])                 # first character
print(s[-1])                # last character
print(s[0:5])               # slicing
print(s.upper())            # convert to uppercase
print(s.lower())            # convert to lowercase
print(s.replace("world", "python"))
print(len(s))

# Loop through characters
for ch in s:
    print(ch, end=" ")
print()


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain basic string operations in Python for a DSA beginner.
Use the code in 01_basics.py as reference.

Also cover:
1. Are strings mutable or immutable in Python?
2. Common string methods used in interviews
3. How to reverse a string in Python
4. 4 practice problems on strings for beginners
"""
*************************************************************************************************************************************************************************************************************
*************************************************************************************************************************************************************************************************************
Topic: Basic String Operations in Python

 1. Explain Basic String Operations in Python

A **string** is a sequence of characters enclosed within single quotes, double quotes, or triple quotes.

Example:

```python
s = "hello world"

print(s[0])        # First character
print(s[-1])       # Last character
print(s[0:5])      # String slicing
print(s.upper())   # Convert to uppercase
print(s.lower())   # Convert to lowercase
print(s.replace("world", "python"))
print(len(s))      # Length of string
```

**Output:**

h
d
hello
HELLO WORLD
hello world
hello python
11


### Important String Operations

1. **Indexing:** Access individual characters using their index.
2. **Slicing:** Extract a portion of a string.
3. **Uppercase:** Convert all characters into uppercase using `upper()`.
4. **Lowercase:** Convert all characters into lowercase using `lower()`.
5. **Replace:** Replace a particular substring using `replace()`.
6. **Length:** Find the number of characters using `len()`.

### Loop Through Characters

We can use a `for` loop to access each character in a string.

```python
s = "hello world"

for ch in s:
    print(ch, end=" ")
```

**Output:**
```text
h e l l o   w o r l d
```
*************************************************************************************************************************************************************************************************************
2. Are Strings Mutable or Immutable in Python?

Strings in Python are **immutable**.

Immutable means that once a string is created, its individual characters cannot be changed directly.

Example:

```python
s = "hello"

# Trying to modify a character
s[0] = "H"

print(s)
```

**Output:**
```text
TypeError: 'str' object does not support item assignment
```

### How to Modify a String?

We can create a new string using string operations.

```python
s = "hello"

s = "H" + s[1:]

print(s)
```

**Output:**
```text
Hello
```

**Key Point:** Strings are immutable, but we can create new strings using existing strings.
*************************************************************************************************************************************************************************************************************
 3. Common String Methods Used in Interviews

Python provides several built-in string methods.

| Method | Description | Example |
|---|---|---|
| `upper()` | Converts to uppercase | `"hello".upper()` |
| `lower()` | Converts to lowercase | `"HELLO".lower()` |
| `strip()` | Removes leading and trailing spaces | `" hello ".strip()` |
| `replace()` | Replaces characters or words | `"hello".replace("h","H")` |
| `split()` | Splits a string into a list | `"a b".split()` |
| `join()` | Joins elements into a string | `"-".join(["a","b"])` |
| `find()` | Finds the position of a substring | `"hello".find("e")` |
| `count()` | Counts occurrences | `"hello".count("l")` |
| `startswith()` | Checks the starting characters | `"hello".startswith("he")` |
| `endswith()` | Checks the ending characters | `"hello".endswith("lo")` |
| `capitalize()` | Capitalizes the first character | `"hello".capitalize()` |

These methods are frequently useful in coding interviews and string-based problems.
*************************************************************************************************************************************************************************************************************
4. How to Reverse a String in Python?

String reversal means arranging the characters in the opposite order.

There are three common approaches.

### Method 1: Using Slicing

```python
s = "python"

reverse = s[::-1]

print(reverse)
```

Output:
```text
nohtyp
```

### Method 2: Using a For Loop

```python
s = "python"
reverse = ""

for ch in s:
    reverse = ch + reverse

print(reverse)
```

Output:
```text
nohtyp
```

### Method 3: Using reversed()

```python
s = "python"

reverse = "".join(reversed(s))

print(reverse)
```

Output:
```text
nohtyp
```

**Complexity:**
- Time Complexity: O(n)
- Space Complexity: O(n) for the resulting reversed string.
*************************************************************************************************************************************************************************************************************
5. Four Practice Problems on Strings for Beginners

### Problem 1: Reverse a String

Write a Python program to reverse a given string.

```python
s = "hello"

reverse = s[::-1]

print("Reversed string:", reverse)
```

Output:
```text
Reversed string: olleh
```

### Problem 2: Check Whether a String Is a Palindrome

A palindrome is a word that reads the same forward and backward.

```python
s = "madam"

if s == s[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")
```

Output:
```text
Palindrome
```

### Problem 3: Count Vowels in a String

Write a program to count the number of vowels in a given string.

```python
s = "hello world"
count = 0

for ch in s:
    if ch.lower() in "aeiou":
        count += 1

print("Number of vowels:", count)
```

Output:
```text
Number of vowels: 3
```

### Problem 4: Count the Frequency of a Character

Write a program to count how many times a particular character appears in a string.

```python
s = "programming"

ch = "m"

count = s.count(ch)

print("Character frequency:", count)
```

Output:
```text
Character frequency: 2
```

## Conclusion

Strings are an important data structure in Python and DSA.

By learning indexing, slicing, string methods, immutability, and string reversal, we can solve many string-based coding problems.

Practising these concepts helps improve logical thinking and prepares us for technical interviews.
*************************************************************************************************************************************************************************************************************
*************************************************************************************************************************************************************************************************************


