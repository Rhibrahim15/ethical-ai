Step 1 - Do it yourself

 # 1: Write pseudocode for a function that checks if a string is a palindrome.

# Ans:
  START
  
  FUNCTION is_palindrome(string)

   SET length = length of the string
   FOR i from 0 to (length // 2)
    IF string[i] is NOT equal to string[length -i -1] THEN
       RETURN False
    END IF
   END FOR

   RETURN True
  
  END FUNCTION

  END


 # 2: Implement your solution in Python.

# Ans:

 def is_palindrome(string):

    length = len(string)

    for i in range(0, length//2):
      if (string[i] != string[length -i-1]):
        return False

    return True




#  3: Test with examples like "racecar", "hello", and "A man a plan a canal Panama".

# Ans: 
  def main():

    string1 = "racecar"
    print(is_palindrome(string1))
    string2 = "hello"
    print(is_palindrome(string2))
    string3 = "A man a plan a canal Panama"
    print(is_palindrome(string3))

main()

# 4: Add comments explaining your reasoning.

# Ans:

#def is_palindrome(string): is a function declation, we are declaring a function is_palindrome that has argument string

#length = len(text) this indicates the length of the text (string)

#for i in range(0, length//2): this loops through the code and divide it into 2 without the remainder

#if (text[i] != text[length -i-1]): if the code was divided into 2 and the length of the right hand side is not equal to that of the left hand side

#return False it will return false saying this is not apalindrome

#else it will return true, meaning that the given string is palindrome

# Step 2 - Use AI to learn

## Now that your function works, use AI to go deeper:
"I wrote a palindrome function. Here's my code:
[insert your code]

What's the time complexity?
What edge cases might I miss?
Are there better approaches?

# Ans:
Here is what I got from the AI

## Time complexity

* **Time:** **O(n)**
  You loop through half the string, but constants don’t matter in Big-O, so it’s still linear.

* **Space:** **O(1)**
  You’re not creating any extra data structures—just comparing characters in place.

That’s already optimal for this problem in terms of asymptotic complexity.

---

## Edge cases you might miss

Your function works perfectly for **exact, literal palindromes**, but depending on what you *intend* “palindrome” to mean, a few cases might surprise you:

### 1. Case sensitivity

```python
"Racecar"  # returns False
```

If you want this to count as a palindrome, you’d need to normalize case.

---

### 2. Whitespace and punctuation

```python
"nurses run"        # False
"A man, a plan..."  # False
```

Many definitions of palindrome ignore spaces and punctuation.

---

### 3. Empty string

```python
""  # returns True
```

This is actually fine and mathematically reasonable, but worth deciding intentionally.

---

### 4. Non-string input

```python
is_palindrome(None)
is_palindrome(12321)
```

These will raise errors. You may want to enforce or convert input types.

---

### 5. Unicode / normalization

```python
"réifier"  # may behave unexpectedly depending on normalization
```

This only matters if you’re working with international text, but it’s a real-world gotcha.

---

## Better approaches?

### 1. Pythonic slicing

Simpler, same complexity, arguably clearer:

```python
def is_palindrome(text):
    return text == text[::-1]
```

* **Time:** O(n)
* **Space:** O(n) because of the copy

This trades memory for readability.

---

### 2. Two-pointer approach (what you already did)

You’re already using the **best algorithmic approach** if you care about space:

```python
left, right = 0, len(text) - 1
while left < right:
    if text[left] != text[right]:
        return False
    left += 1
    right -= 1
return True
```

Same idea, just a different style.

---

### 3. Normalized palindrome (most “real-world” version)

If you want something more robust:

```python
import re

def is_palindrome(text):
    cleaned = re.sub(r'[^a-z0-9]', '', text.lower())
    return cleaned == cleaned[::-1]
```

Handles:

* Case
* Spaces
* Punctuation

---

## Bottom line

* Your solution is **correct, efficient, and optimal** for strict palindromes.
* Time complexity: **O(n)**, space: **O(1)** — excellent.
* “Better” depends on **definition** (strict vs human-friendly) and **style** (clarity vs memory).



# Step 3 - Reflection

   ## What did you learn from solving it before asking AI?

# Ans:
 most of the problems need to be **understood**, so when you understand the problem **you got half of it answered**.
 I also learnt that **breaking down the problem or writing a psedo code** can help you write the code easily 

  ## How is your understanding different now?

# Ans:
 You can use AI to learn, explore, and deepen your undertstanding, but trying it or writing it yourself **without using AI** helps you develop a **problem solving skills and deep thinking.**

  ## Could you now write similar functions (e.g., reverse a string) without help?

# Ans:
 Yes, I can, because I do not rely solely on AI.