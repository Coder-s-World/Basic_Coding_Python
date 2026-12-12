# Q1: Printing a 2D Pattern (O(n^2))
# Problem: Print a right-angled triangle of stars with rows = 4.

# *
# **
# ***
# ****

rows = 4

for i in range(1, rows + 1):
    for j in range(i) :
        print( "*" , end = "")
    print()

# Explanation: The outer loop controls the row number (1 to 4), while the inner loop prints i stars per row. Total operations scale as $\frac{n(n+1)}{2}$, which is $O(n^2)$ time complexity.

#--------------------------------------------------------------------------------
   
# Q2: Flattening a 2D Matrix (O(R*C))
# Problem: Extract all numbers from a 2D grid into a single flat list.

matrix = [[1, 2, 3],
          [4, 5, 6]
         ]
combined_matrix = []

for row in matrix :
    for value in row :
        combined_matrix.append(value)
print(combined_matrix)

# Explanation: Every row (R) and every column (C) is visited once, giving O(R \times C) time complexity.

# Q3: Finding Duplicate Pairs (O(n^2) Brute Force)
# Problem: Find all pairs of numbers in a list that add up to target = 10.

nums = [2, 4, 4, 6, 8, 5,2]
target = 10

for i in range(len(nums)):
    for j in range(i+1, len(nums)) :
        if nums[i] + nums[j] == target :
            print(f"pair : {nums[i] , nums[j]}")

#--------------------------------------------------------------------------------
# Q4: Optimizing Nested Loops from O(n^2) to O(n)
# Problem: Check if two lists share any common element—first using a nested loop (O(n * m)), then optimized with a set (O(n + m)).

list_a = [1, 2, 3, 4, 5]
list_b = [7, 8, 3, 9]

# O(n + m) approach using a set lookup (O(1) average lookup)
set_a = set(list_a)
has_common = False

for item in list_b:
    if item in set_a:
        has_common = True
        break

print(f"Common element exists: {has_common}")
# Output: Common element exists: True

# Explanation: Nested loops over two lists take O(n * m) time. Converting one list to a set reduces lookups from O(n) to O(1), dropping overall complexity to linear O(n + m).

# -------------------------------------------------------------------------------

# Q5: Multiplication Table Grid (O(n^2))
# Problem: Generate a 3x3 multiplication table using nested loops.

n = 3

for i in range(1, n + 1) :
    for j in range(1, n + 1):
        print(f"{i * j:2}", end = " ")
    print()