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
