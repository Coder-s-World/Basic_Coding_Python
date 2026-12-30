# Level 1 – Beginner
# Easy

# Focus: Base conditions and simple recursive calls.
# 1. Print numbers from N to 1.

def print_num(n) :
    
    if n == 0 :
        return 
    
    print(n)
    print_num(n-1)

print_num(5)    
    
# 2. Print numbers from 1 to N.

def print_num(n) :
    if n == 0 :
        return 
    
    print_num(n - 1)
    print(n)

print_num(5)

# 3. Find the sum of first N natural numbers.

def sum(n) :
    
    if n == 0 :
        return 0
    
    return n + sum(n-1)

result = sum(5)
print("sum of first N natural number : ",result)

# 4. Find the factorial of a number.

def factorial(n) :
    
    if n == 0 or n == 1:
        return 1
    
    return n * factorial(n-1)

result = factorial(5)
print("factorial of number is : ", result)


# 5. Find the sum of digits of a number.
def sum_digit(num) :
    
    if num == 0 :
        return 0
    
    return (num % 10) + sum_digit(num // 10)

print("sum of digit is :",sum_digit(546))   

# 6. Count the number of digits in a number.

def count_digit(num) :
    
    if num == 0 :
        return 0
    
    return 1 + count_digit(num // 10 )     

print("number of digits are : ", count_digit(54568))


# 7. Calculate (a^b) using recursion.
#  Write a Python program using recursion to calculate (a^b), where a is the base and b is a non-negative integer exponent.

def power(a,b) :
    if b == 0 :
        return 1
    
    return a * power( a, b - 1)

base = 2
exp = 4
res = power(base,exp)
print(f"power of {base} and {exp} is : {res}")

# 8. Reverse a string using recursion.

def rev_string(text) :
    
    if text == "" :
        return ""
    
    return rev_string(text[1:]) + text[0]

rev = rev_string("python")
print(rev)

# 9. Check whether a string is palindrome.
#  A palindrome is a string that reads the same forward and backward. Ex : madam

def pali_string(text) :
    
    if len(text) <= 1 :
        return True
    
    if text[0] != text[-1] :
        return False 
    
    return pali_string(text[1 : -1])

print(pali_string("madam"))
print(pali_string("sir"))

# 10. Find the product of digits of a number.

def prod_digit(num) :
    if num < 10 :
        return num
    
    return (num % 10) * prod_digit(num // 10)    

res = prod_digit(1234)
print(f"product of digit of number is : {res}")      

# 11. Print all even numbers from N to 2 using recursion.

def even_print(num) :
    if num < 2 :
        return 
    
    if num % 2 != 0 :
        num -= 1
            
    print(num)
    even_print(num - 2 )
    
even_print(10)

# 12. Find the sum of all odd numbers from 1 to N using recursion

def sum_odd(num) :
    if num <= 0 :
        return 0
    
    if num % 2 == 0 :
        num -= 1
    
    return num + sum_odd(num - 2)

print("addition of odd numbers from 1 to n is : ",sum_odd(10))

# 13. Find the product of numbers from 1 to N using recursion

def prod_num(num) :
    if num == 1 :
        return 1
    
    return num * prod_num(num- 1)

print("product of number is : ", prod_num(5))

# 14. Count how many times digit 7 appears in a number using recursion

def count_7(num) :
    
    if num == 0 :
        return 0
    
    return (1 if num % 10 == 7 else 0) + count_7(num // 10)

print(count_7(456797))

# 15. Check whether a number is a palindrome using recursion

def reverse_num(n, rev = 0) :
    if n == 0:
        return rev
    
    last_digit = n % 10
    rev = rev * 10 + last_digit
    
    return reverse_num(n // 10 ,rev)
    
def is_palindrome(n) :
    return n == reverse_num(n)

print(is_palindrome(121))
print(is_palindrome(123))
print(is_palindrome(1221))

# -------------------------------------------------------------------------------

# Level 2: Intermediate Recursion

# 16. Print numbers from 1 to N using recursion without using a loop.

# 17. Find the sum of squares of the first N natural numbers using recursion.

def square_sum(n) :
    if n == 0 :
        return 0
    
    return n * n + square_sum(n-1)

print("sum of squares of number is : ", square_sum(3))

# 18. Find the GCD of two numbers using recursion
# GCD means Greatest Common Divisor.

def gcd(a,b) :
    if b == 0:
        return a
    
    return gcd(b, a % b)

a = 18
b = 40

print(f"GCD of {a} and {b} is : {gcd(a, b)}")

# 19. Find the nth Fibonacci number using recursion
# Fibonacci sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21...

def finobacci(n) :
    if n == 0 :
        return 0
    
    if n == 1 :
        return 1
    
    return finobacci(n - 1) + finobacci(n - 2)

n = 6 

print(f"the {n}th term of fibonacci series is : {finobacci(n)}") 

# 20. Find the sum of elements in a list using recursion

def sum_list(numbers) :
    if len(numbers) == 0 :
            return 0
    
    return numbers[0] + sum_list(numbers[1:])

numbers = [10, 20, 30, 40]
print(f"sum of the list is : {sum_list(numbers)}")

# 21. Find the maximum element in a list using recursion

def find_max(arr):
    if len(arr) == 1:
        return arr[0]

    maximum = find_max(arr[1:])

    if arr[0] > maximum:
        return arr[0]

    return maximum

numbers = [12, 45, 7, 89, 23]

print("maximum element in list is : ", find_max(numbers))

# 22. Count the number of vowels in a string using recursion

def count_vowel(text) :
    if text == "":
        return 0
    
    if text[0].lower() in "aeiou" :
        return 1 + count_vowel(text[1:])
    
    return count_vowel(text[1:])

text = "educaTiOn"
print(f"number of vowels in \"{text}\" are : " ,count_vowel(text))

# 23. Remove all occurrences of a particular character from a string

def remove_char(text, ch) :
    if text == "":
        return ""   
    
    if text[0] == ch :
        return remove_char(text[1:], ch)  
    
    return text[0] + remove_char(text[1:],ch)   

print(remove_char("banana","a"))

# 24. Check whether a list is sorted in ascending order using recursion

def is_sorted(arr):
    if len(arr) <= 1:
        return True

    if arr[0] > arr[1]:
        return False

    return is_sorted(arr[1:])

print(is_sorted([2, 4, 6, 8, 10]))
print(is_sorted([2, 5, 3, 8]))

# 25. Find the binary representation of a decimal number using recursion

def decimal_to_binary(n):
    if n == 0:
        return ""

    return decimal_to_binary(n // 2) + str(n % 2)

print(decimal_to_binary(10))

# ------------------------------------------------------------------------------

# Level 3 – Advanced Recursion

# 26. Find the second-largest element in a list using recursion

def second_largest(arr, i=0, first=float('-inf'), second=float('-inf')):

    if i == len(arr):
        return second

    if arr[i] > first:
        second = first
        first = arr[i]

    elif first > arr[i] > second:
        second = arr[i]

    return second_largest(arr, i + 1, first, second)


arr = [12, 45, 7, 89, 23]
print(second_largest(arr))

# 27. Find the sum of all elements in a nested list using recursion

def nested_sum(arr):
    
    total = 0

    for item in arr:
        if isinstance(item, list):
            total += nested_sum(item)
        else:
            total += item

    return total

print(nested_sum([1, [2, 3], [4, [5, 6]]]))


# 28. Print all subsequences of a string using recursion
#  A subsequence is formed by either including or excluding each character, while maintaining the original order.

def subsequences(s, current ="") :
    if s == "" :
        print(current)
        return
    
    subsequences(s[1:], current + s[0])
    subsequences(s[1:], current)
    
print(subsequences("abc"))

# 29. Print all permutations of a string using recursion
# A permutation means arranging characters in different possible orders.

def permutations(s, current = "") :
    if s == "" :
        print(current)
        return
    
    for i in range(len(s)) :
        permutations(s[:i] + s[i+1:], current + s[i])
        
permutations("abc")

# 30. Find an element in a list using recursive binary search

def binary_search(arr, target, low, high) :
    if low > high :
        return -1
    
    mid = (low + high) // 2
    
    if arr[mid] == target :
        return mid
    
    if target < arr[mid] :
        return binary_search(arr, target, low, mid - 1)
    
    return binary_search(arr, target, mid +1, high)

arr = [10, 20, 30, 40, 30, 60, 70,50]
print(binary_search(arr, 50, 0, len(arr)-1 ))

# 31. Find the product of all elements in a list using recursion

def product(arr):
    if len(arr) == 0:
        return 1

    return arr[0] * product(arr[1:])


print(product([2, 3, 4, 5]))

# 32. Check whether a string contains consecutive duplicate characters using recursion

def has_duplicate(s) :
    if len(s) <= 1 :
        return False
    
    if s[0] == s[1] :
        return True
    
    return has_duplicate(s[1:])

print(has_duplicate("hello"))
print(has_duplicate("world"))

# 33. Find the first occurrence of an element in a list using recursion

def first_occurance(arr, target, index = 0) :
    if index == len(arr) :
        return -1
    
    if arr[index] == target :
        return index
    
    return first_occurance(arr, target, index + 1)

print(first_occurance([10, 20, 30, 20, 40], 20))

# 34. Generate all binary strings of length N using recursion

def binary_strings(n, current=""):
    if len(current) == n:
        print(current)
        return

    binary_strings(n, current + "0")
    binary_strings(n, current + "1")


binary_strings(2)

# 35. Solve the Tower of Hanoi problem using recursion

'''
This is a classic advanced recursion problem.

There are three rods:
- A = Source
- B = Auxiliary
- C = Destination
The objective is to move all disks from A to C.

Rules:
1. Move only one disk at a time.
2. Never place a larger disk on a smaller disk.
3. Use the auxiliary rod when needed.
'''

def tower_of_hanoi(n, source, auxiliary, destination):
    if n == 1:
        print(source, "->", destination)
        return

    tower_of_hanoi(n - 1, source, destination, auxiliary)

    print(source, "->", destination)

    tower_of_hanoi(n - 1, auxiliary, source, destination)


tower_of_hanoi(3, "A", "B", "C")


