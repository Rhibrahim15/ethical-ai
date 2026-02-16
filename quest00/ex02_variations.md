# 1. Modify your palindrome function to:

        Ignore spaces and punctuation.

        Be case-insensitive.

        Return the position where the string stops being a palindrome (if not one).
# Ans: 
  def is_palindrome(string):
      cleaned = ""

      for char in string:
         if char.isalnum():
             cleaned += char.lower()

    left = 0
    right = len(cleaned) - 1

    while left < right:
         if cleaned[left] != cleaned[right]:
              return False, left, right

         left += 1
         right += - 1
    return True, None, None

# 2. After your first attempt, ask AI:

# Ans:
 The AI told me that it is big improvement, but for it to be more efficient, I should have used the O(1)space by skiping the puntuation during the comparison loop which will keep the memory usage constant(O(1)) regardless of string size.


   
# 3. Reflect on what AI added that you didn't consider initially.
AI added that I should have use the aproach that maintain the constant space complexity of O(1) so that there will be no need of another memeory (RAM) to solve the problem. It was talking about scenarious or ways of meassuring the performance of an algorithm which are the best case, average case, and the worst case.