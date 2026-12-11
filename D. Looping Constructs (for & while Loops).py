# Q1: Iterating with range()
# Problem: Print the first 5 multiples of 3 using a for loop.

n = 5
i = 1

for i in range(1,4) :
    total  = n * i
    print (total, end = " ")

# Q2: Basic while Loop (Countdown)
# Problem: Create a countdown from 5 to 1, then print "Liftoff!".

i = 5

while i > 0 :
    print(i)
    i -= 1
    
# ----------------------------------------------------------------------

# Q3: Loop Control with break
# Problem: Search a list for the first negative number, print it, and immediately stop searching.

list1 = [5,4,3,-5,4,6,2]

for num in list1 :
    if num < 0 :
        print("first negative found : ", num)
        break

# ------------------------------------------------------------------------------------

# Q4: Skipping Iterations with continue
# Problem: Print all numbers from 1 to 7 except multiples of 3.

for i in range(1,8) :
    if i % 3 == 0 :
        continue
    print(i, end = "\n ")

# -----------------------------------------------------------------------

# Q5: Iterating with enumerate()
# Problem: Print each task in a to-do list along with its 1-based position number.

tasks = ["Email team", "Review PR", "Deploy app"]

for id, task in enumerate(tasks, start=1):
    print(id,task)
