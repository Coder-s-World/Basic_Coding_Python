# Q1: Basic Arithmetic & Floor Division vs. Modulo
# Problem: Given total_seconds = 3850, calculate how many full hours, remaining full minutes, and leftover seconds this equals.

total_seconds = 3850

hours = total_seconds // 3600
remaining_seconds = total_seconds % 3600

minute = remaining_seconds // 60 
seconds = remaining_seconds % 60

print("hours",hours)
print("seconds",seconds)
print("minute",minute)

# ---------------------------------------------------------------------------


# Q2: Exponentiation and Operator Precedence (PEMDAS)Problem: Calculate compound interest using the formula $A = P(1 + r)^t$ where P = 1000, r = 0.05, and t = 3.

1000*10/100
100*3
1000+300

principal_amount = 1000
rate = 0.05 # %
tenure = 3 # year

interest = principal_amount * (1 + rate) ** tenure
print("Interest is : ", round(interest ,2))

# -------------------------------------------------------------------------------

# Q3: Logical and & or for Eligibility
# Problem: Check if a user can access a premium feature. They must be at least 18 years old AND either have a subscription OR a valid promo code.

age = 19
has_subscription = False
has_promo = True

has_access = (age > 18) and (has_subscription == True or has_promo == True)
print(has_access)

# -------------------------------------------------------------------------------

# Q4: Using the not Operator and Truthiness
# Problem: Verify that a username string is not empty and is not banned.

username = "coder99"
is_banned = False

is_valid = not is_banned  and bool(username)
print(is_valid)

# Q5: Chained Comparison Operators
# Problem: Check if a temperature reading (temp = 22.5) falls strictly inside the comfortable range of 18°C to 25°C.

temp = 22.5
is_comfortable = 18 < temp < 25
print(is_comfortable)