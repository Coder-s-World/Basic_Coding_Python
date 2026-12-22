# Level 1: Core Basics 

# Q1. Create a file and write data into it.
# Question: Write a Python program to create a file named demo.txt and write "Welcome to Python File Handling" into it.

file = open("demo.txt","w")
file.write("welcome to the python File handling")
file.close()

# open() opens or creates a file.
# Important: If the file already exists, "w" mode overwrites its existing content.

# Q2. Read the content of a file.
# Question: Write a program to read the content of demo.txt.

file = open("demo.txt","r")
data = file.read
print(data)
file.close()

# Q3. Append data into an existing file.
# Question: Add "Learning Python is easy" to the existing demo.txt file without deleting previous content.

file = open("demo.txt","a")
file.write("\nLearning Python is easy")
file.close()

'''
- "a" means append mode.
- It adds new content at the end.
- Existing content remains unchanged.
- \n moves the new content to the next line.
'''

# Q4. Read a file line by line.
# Question: Write a program to read a file and display each line separately.

file = open("demo.txt","r")
for line in file :
    print(line.strip())
file.close()

'''
- A file object can be used directly in a for loop.
- Each iteration reads one line.
- strip() removes unnecessary whitespace and newline characters.
'''

# Q5. Count the number of characters in a file.
# Question: Write a program to count the total number of characters in a file.

file = open("demo.txt","r")
data = file.read()
count = len(data)
print("Total character : ", count)
file.close()

'''
- read() retrieves the entire content.
- len() counts the characters.
- Spaces and newline characters are also counted.
'''

# Level 2: Basic Logic Building

# Q6. Count the number of lines in a file.
# Question: Write a program to count how many lines are present in a file.


file = open("demo.txt" , "r")
count = 0
for line in file :
    count += 1
print("total lines", count)
file.close()

# Q7. Count words in a file.
# Question: Write a program to count the total number of words in a text file.

file = open("demo.txt","r")
data = file.read()
words = data.split()
print("total words : ", len(words))
file.close()

# Q8. Count vowels in a file.
# Question: Write a program to count the total number of vowels in a file.

file = open("demo.txt", "r")
data = file.read().lower()
count = 0

for ch in data :
    if ch in "aeiou" :
        count += 1

print("total vowels : ", count)
file.close()

# Q9. Search for a particular word in a file.
# Question: Write a program to check whether the word "Python" exists in a file.
    
file = open("demo.txt", "r")
data = file.read()
if "python" in data :
    print("found")
else :
    print("not found")
file.close()

# Q10. Copy content from one file to another.
# Question: Write a program to copy all content from source.txt to destination.txt.

source = open("source.txt", "r")
data = source.read()

destination = open("destionation.txt", "w")
destination.write(data)
source.close()
destination.close() 

# Level 3: Intermediate File Handling
# Focus: File pointers, context managers, exception handling and advanced reading.

# Q11. Use the with statement to read a file.
# Question: Write a program to read a file using the with statement.

with open("demo.txt","r") as file :
    data = file.read()
    print(data)

# - with is a context manager.- It automatically closes the file.

# Q12. Read the first 10 characters from a file.
# Question: Write a program to read only the first 10 characters.

with open("demo.txt","r") as file :
    data = file.read(10)
    print(data)
    
# - read(10) reads only 10 characters. - It does not read the entire file.

# Q13. Understand the tell() and seek() methods.
# Question: Write a program to display the current file pointer position and move it to the beginning.

with open("demo.txt","r") as file :
    print(file.tell())
    file.read(5)
    print(file.tell())
    print(file.seek(0))
    print(file.tell())

# - tell() returns the current file pointer position.
# - read(5) reads five characters.
# - seek(0) moves the pointer to the beginning.

# Q14. Handle a file-not-found exception.
# Question: Write a program to handle an error when a file does not exist.

try :
    with open("demo.txt", "r") as file :
        print(file.read())

except FileNotFoundError :
    print("file does not exist")
    
# Q15. Count uppercase and lowercase characters.
# Question: Write a program to count uppercase and lowercase letters in a file.

with open("demo.txt","r") as file :
    data = file.read()
    
    lower_count = 0
    upper_count = 0
    
    for ch in data :
        if ch.isupper():
            upper_count += 1 
        if ch.islower():
            lower_count += 1

    print("uppercase : ", upper_count)
    print("lowercase :", lower_count )

# Level 4: Advanced File Handling
# Focus: Practical file operations and structured data.

# Q16. Write a list into a file.
# Question: Write a Python program to store a list of student names in a file.

students = ["Rahul", "Amit", "Priya", "Sneha"]

with open("data.txt" , "w") as file :
    for names in students :
        file.write(names + "\n")

# Q17. Remove a particular line from a file.
# Question: Remove the line containing "Amit" from students.txt.

with open("data.txt","r") as file :
    lines = file.readlines()

with open("data.txt","w") as file :
    for line in lines :
        if line.strip() != "Amit" :
            file.write(line)


# readlines() reads all lines into a list.

# Q18. Find the longest word in a file.
# Question: Write a program to find the longest word in a text file.

with open("data.txt","r") as file :
    words = file.read().split()
    longest = max(words, key = len)
    print("longest word : ", longest)

# split() separates the content into words. 
# max() finds the element with the highest value.  
# key=len tells Python to compare words by their length.

# Q19. Store data in a CSV file.
# Question: Write student details into a CSV file.

import csv

students = [
    ["Name", "Age", "Marks"],
    ["Rahul", 21, 85],
    ["Amit", 22, 90],
    ["Priya", 20, 95]
]

with open("students.csv", "w", newline="") as file :
    writer = csv.writer(file)
    writer.writerows(students)

# Q20. Store and retrieve JSON data.
# Question: Write a program to store student information in JSON format and read it back.

import json

student = {
    "name": "Rahul",
    "age": 21,
    "marks": 85
}

with open("student.json", "w") as file :
    json.dump(student, file, indent = 4)

with open("student.json","r") as file :
    data = json.load(file)
print(data)

# - json is used to work with JSON data.
# - json.dump() writes Python data into a JSON file.
# - json.load() reads JSON data from a file.
# - indent=4 makes the JSON file readable

# Level 5: Real-World Problem Solving 
# Focus: Combining file operations with Python logic.

# Q21. Find the frequency of each word in a file.
# Question: Count how many times each word appears in a file.

with open("data.txt","r") as file :
    
    words = file.read().lower().split()
    
    frequency = {}
    
    for word in words :
        frequency[word] = frequency.get(word, 0) + 1
    
    print(frequency)

# Q22. Find duplicate lines in a file.
# Question: Write a program to identify duplicate lines in a file.

with open("demo.txt" , "r") as file :
    lines = file.readlines()
    
    seen = set()
    
    for line in lines :
        
        if line in seen :
            print("duplicate : ", line)
        else :
            seen.add(line)    

# Q23. Merge two text files into a third file.
# Question: Merge file1.txt and file2.txt into merged.txt.

with open("file1.txt", "r") as f1 :
    data1 = f1.read()

with open("file2.txt", "r") as f2 :
    data2 = f2.read()

with open("merge.txt", "w") as f3 :
    f3.write(data1)
    f3.write("\n")
    f3.write(data2)

# Q24. Find the second-largest number stored in a file.
# Question: Assume a file contains numbers separated by spaces. Find the second-largest distinct number.

with open("numbers.txt", "r") as file:

    data = file.read()
    num = list(map(int, data.split()))

    if len(set(num)) < 2 :
        print("second largest number does not exist")
    
    else :
        
        largest = max(num)
        
        while largest in num :
            num.remove(largest)
        
        second_largest = max(num)
        print("second Largest : ", second_largest)
        
# Q25. Create a simple student management system using files.
# Question: Create a program that allows users to add and view student records using a text file.

def add_student() :
    
    name = input("enter student name : ")
    age = int(input("enter your age"))
    marks = int(input("enter your marks : "))

    with open("student.txt", "a") as file :
        file.write(f"{name}, {age}, {marks}")
    
    print("student added successfully")

def view_students() :
    
    try :
        with open("student.txt", "r") as file :
            for line in file :
                print(line.strip())
                
    except  FileNotFoundError :
        print("no student records found")        
       
while True :
    
    print("\n 1. Add student")
    print("2. view student")
    print("3. Exit")
    
    choice = input("enter choice : ")
    
    if choice == "1" :
        add_student()
    elif choice == "2" :
        view_students()
    elif choice == "3" :
        break
    else :
        print("invalid choice")
        