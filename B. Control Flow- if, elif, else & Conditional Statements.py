# Q1: Basic if / else (Even or Odd)
# Problem: Determine whether a given integer is even or odd.

num = 2

if num % 2 == 0 :
    print("even")
else :
    print("odd")
    
# Q2: Multi-branch Grading System (if / elif / else)
# Problem: Assign a letter grade based on a numeric score (90+ = A, 80-89 = B, 70-79 = C, below 70 = F).

score = 55

if score >= 90:
    grade = "A"
elif score >= 80 :
    grade = "B"
elif score >= 70 :
    grade = "C"
else :
    grade = "F"

print(f"grade : {grade}")
    

# Q3: Nested Conditionals (Leap Year Checker)
# Problem: A year is a leap year if it is divisible by 4, EXCEPT years divisible by 100 are not leap years, UNLESS they are also divisible by 400.

year = 2001

if year % 4 == 0 :
    if year % 100 == 0:
        if year % 400 == 0 :
            print("lear year")
        else :
            print("not leap year")
    else :
        print("leap year")
else :
    print("not leap year") 
           
'''
Notice something important:
    - If not divisible by 4 -> ot leap year
    - If divisible by 4 but not 100 → Leap year.
    - If divisible by 100 but not 400 → Not a leap year.
    - If divisible by 400 → Leap year.
'''

# Q4: Ternary Conditional Expression (One-Liner)
# Problem: Assign shipping cost (0 if cart total is 50 or more, otherwise 10) in a single line.

cart_total = 95
shipping_cost = 0 if cart_total >= 50 else 10 
print(f"shipping_cost,{shipping_cost}")

# Q5: Membership Testing with in
# Problem: Check if a file extension belongs to an allowed list of image formats.

filename = "images.png"
allowed_extention = ["img","png","jpeg"]

if filename[-3:] in allowed_extention :
    print("valid image format")
else :
    print("unsupported format")