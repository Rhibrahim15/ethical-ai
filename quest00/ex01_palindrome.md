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
def is_palindrome(string):

    length = len(string)

    for i in range(0, length//2):
      if (string[i] != string[length -i-1]):
        return False

    return True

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
 From what AI told me, I understand that:
 -The time complexity is linear O(n), the code iterates through half the string (length//2), hence it is moving in linear and the time complexity remains linear.
 While the space complexity remains constant O(1) because I am using only few variables (length and i).

 -The edge cases I missed was case sensitivity, whitespace and punctuation, and empty string.

 -There are better approaches but it depends on the value one needs, readability or robustness.

# Step 3 - Reflection

   ## What did you learn from solving it before asking AI?

# Ans:
 Solving by doing research and without relying on AI gives me confidence, sense of pride that I did it myself without generating from AI.
 I realised that most of the problems need to be **understood**, so when you understand the problem **you got half of it answered**.
 I also learnt that **breaking down the problem or writing a psedo code** can help you write the code easily. 

  ## How is your understanding different now?

# Ans:
 You can use AI to learn, explore, and deepen your undertstanding, but trying it or writing it yourself **without using AI** helps you develop a **problem solving skills and deep thinking strategy.**

  ## Could you now write similar functions (e.g., reverse a string) without help?

# Ans:
 Yes, I can, because I do not rely solely on AI.