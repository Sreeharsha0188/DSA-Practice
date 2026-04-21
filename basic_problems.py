# DSA Practice - Basic Problems

# 1. Reverse an array
def reverse_array(arr):
    return arr[::-1]

print("Reversed:", reverse_array([1, 2, 3, 4, 5]))


# 2. Find maximum element
def find_max(arr):
    max_val = arr[0]
    for num in arr:
        if num > max_val:
            max_val = num
    return max_val

print("Max:", find_max([10, 20, 5, 8]))


# 3. Check palindrome
def is_palindrome(s):
    return s == s[::-1]

print("Palindrome:", is_palindrome("madam"))


# 4. Count vowels
def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count

print("Vowels:", count_vowels("Hello World"))


# 5. Sum of elements
def sum_array(arr):
    total = 0
    for num in arr:
        total += num
    return total

print("Sum:", sum_array([1, 2, 3, 4, 5]))
