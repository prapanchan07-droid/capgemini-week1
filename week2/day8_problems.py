from utils import count_vowels, is_palindrome, second_largest

text = input("Enter a word or sentence: ")
print("Palindrome:", is_palindrome(text))
print("Vowels:", count_vowels(text))
numbers = [int(n) for n in input("Numbers separated by spaces: ").split()]
print("Second largest:", second_largest(numbers))
