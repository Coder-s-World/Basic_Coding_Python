# Q1: Accumulator Pattern (Sum & Average)
# Problem: Calculate the average of a list of exam scores without using sum().

scores = [50,40,60,80,90]
total_score = 0
count = len(scores)

for score in scores:
    total_score = total_score + score
print(total_score)

average_score = total_score / count
print(average_score)

# -------------------------------------------------------------------------

# Q2: Filtering into a New List
# Problem: Extract only words longer than 4 characters from a sentence.

sen = "Python is very easy to learn"
words = sen.split()
new_sen = []

for word in words :
    if len(word) > 4 :
        new_sen.append(word)
    
print(new_sen)

# ------------------------------------------------------------------------------------

# Q3: Finding Maximum Value Manually
# Problem: Find the largest number in a list without using Python's built-in max().

nums = [14, 62, 9, 87, 31]
largest_num = nums[0]

for num in nums :
    if num > largest_num :
        largest_num = num
print(largest_num)

# Q4: Counting Frequency with a Dictionary
# Problem: Count how many times each character appears in "banana".

word = "banana"
counts = {}

for char in word :
    if char in counts :
        counts[char] += 1
    else :
        counts[char] = 1
        
print(counts)

# ---------------------------------------------------------------------------

# Q5: while Loop with else (Prime Number Check)
# Problem: Determine whether num = 29 is a prime number using a for-else loop.

num = 29

for i in range(2,int(num ** 0.5) + 1):
    if num % i == 0:
        print(f"{num} is not prime number")
        break
else :
    print("is prime")   
