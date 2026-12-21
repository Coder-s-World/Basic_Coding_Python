# Level 1 — Beginner (Q1–Q10)

# Basic try, except and finally syntax.
# A return in finally overrides the pending return from try. This is generally discouraged.
# Q1. Write a program that divides two numbers and handles ZeroDivisionError.

try :
    a = 10
    b = 0
    
    result = a / b
    print(result)
    
except ZeroDivisionError :
    print("cannot divide by zero")



# Q2. Write a program that converts a string into an integer. Handle invalid input using ValueError.

try :
    a = "hello"
    int(a)
    print(a)
    
except ValueError :
    print("string cannot be converted to interger") 
    
# Q3. Write a program that accepts two numbers and handles any exception using except Exception.

try :
    a = 10
    b = 0
    
    res = 10 / 0
    print(res)
    
except Exception as e:
    print("something went wrong : ", e)
    
# Q4. Write a program that uses try, except and finally to print three different messages.

try :
    print("inside try")
    result = 10 / 0

except ZeroDivisionError :
    print("inside except")

finally :
    print("inside finally")
    
# Q5. Write a program that asks the user for their age and handles non-numeric input.

try :
    
    age = int(input("Enter your age : "))
    print("age")
    
except ValueError:
    print("enter valid numeric age")

finally :
    print("age verification completed")


    
# Q6. Write a program that accesses an element from a list using an index entered by the user. Handle IndexError.

list1 = [1, 2, 3, 4, 5]

try :
    print(list1[5])
    
except IndexError :
    print("Index is out of range")

except ValueError :
    print("enter valid integer")

finally :
    print("list operation completed")

     
    
# Q7. Write a program that accesses a dictionary key entered by the user. Handle KeyError.

dict1 = {1 : "mona" , 2 : "sona" , 3 : "koma"}

try :
    
    key = input("Enter dictionary key : ")
    print("value : ", dict1[key])

except KeyError :
    print("key does not exist")

finally :
    print("dictionary operation completed")
    
       
# Q8. Write a program that divides two numbers and prints "Operation completed" using finally, regardless of whether an exception occurs.

try :
    a = 4
    b = 2
    
    div = a / b
    print(div)
    
except ZeroDivisionError :
    print("not divide by 0")

finally :
    print("division operation completed")
    
# Q9. Write a program that handles both ValueError and ZeroDivisionError using separate except blocks.

try :
    a = int(input("enter first number : "))
    b = int(input("enter second number :"))

    add = a + b
    print(add)
    
except ZeroDivisionError :
    print("cannot devide by zero")

except ValueError :
    print("please enter valid number")
    
# Q10. Write a program that performs a calculation inside try, handles an exception, and prints "Program ended" using finally.


try:
    print("Program started")

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b

    print("Division result:", result)

except ValueError:
    print("Invalid input")

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Program ended")

# Level 2 — Basic execution flow (Q11–Q16)
# Practice exception flow, skipped statements and execution order.

# Q11. Write a program where an exception occurs in the middle of the try block. Print messages before and after the exception and observe which statements execute.

try :
    print("before exception")
    
    result = 10 / 0
    
    print("after exception")

except ZeroDivisionError :
    print("cannot divide y zero")

finally :
    print("finally executed")
    
# Q12. Write a program where no exception occurs. Use try, except and finally.


try:
    print("Inside try")

    a = 20
    b = 5

    result = a / b

    print("Result:", result)

except ZeroDivisionError:
    print("Exception handled")

finally:
    print("Finally executed")

print("Program completed")


# Q13. Write a program where an exception occurs but the except block handles it. Print a message after the complete try-except-finally structure.


print("Program started")

try:
    print("Inside try")

    x = 10 / 0

    print("After division")

except ZeroDivisionError:
    print("Zero division handled")

finally:
    print("Cleanup completed")

print("Program continues")

print("Program ended")


# Q14. Write a program where an exception occurs but the except block handles a different exception type. Observe what happens to the statements after finally.

print("program started")

try :
    print("inside try 1")
    result = 10 / 0
    print("after execution")

except ValueError :
    print("value error handled")

finally :
    print("finally executed 1")

print("program completed 1")

# Q15. Write a program with three different except blocks handling three different exception types.
'''
The try block stops immediately at the line that raised the error.

Python skips the except block (because the error type doesn't match).

The finally block still runs (that's its guarantee—cleanup always happens).

Once finally finishes, Python re-raises the unhandled exception.

Because the exception is still unhandled, all statements after the try...except...finally block are skipped, and the program terminates with a traceback.
'''

try : 
    a = int(input("enter first number : "))
    b = int(input("enter second number :"))
    
    ope = a + b
    print(ope)
    
    num = [1, 2, 3, 4, 5]
    print(num[5])

except ZeroDivisionError :
    print("cannot divide by zero")

except IndexError :
    print("please enter valid key")

except ValueError :
    print("enter valid numerical value")
    
# Q16. Write a program that raises an exception manually using raise and handles it using except and finally.
# raise allows you to generate an exception intentionally.

try :
    print("program executed")
    age = 15
    
    if age < 18 :
        raise ValueError("age must be 18 or above")
    
    print("eligible")

except ValueError as e:
    print("exception caught")

finally:
    print("Verification completed")

print("Program ended")

# Level 3 — Intermediate (Q17–Q24)
# Multiple exceptions, exception objects and else.

# Q17. Write a calculator program that handles division by zero, invalid input and unsupported operations.

try :

     a = int(input("Enter first number: "))
     b = int(input("Enter second number: "))
     
     operator = input("Enter operator (+, -, *, /): ")
     
     if operator == "+" :
         result = a + b
         
     elif operator == "-" :
         result = a - b

     elif operator == "*" :
         result = a * b
        
     elif operator == "/" :
         result = a / b

     else :
       raise ValueError("invalid operator")

except ValueError as e :
    print("invalid input", e)

except ZeroDivisionError :
    print("cannot divide by zero")

finally :
    print("calculator operation completed")
        
# Q18. Write a program that accepts a number and uses except Exception as e to display the exception message.

try :
    num = int("hello")

except Exception as e :
    print("error occured", e)
    print("exception type, type(e)")
    print("exception class", type(e)._name_)
        
# Q19. Write a program using try, except, else and finally. The else block should print a success message only when no exception occurs.

try :
    a = 10 / 5
    print(a)

except ValueError:
    print("Invalid input")

except ZeroDivisionError:
    print("Cannot divide by zero")

else :
    print("calculation success")
    print(a)

finally:
    print("Program completed")
    
# Else executes only when the try block finishes without raising an exception. It does not execute when an exception is handled.

# Q20. Write a program that accepts a list of numbers and converts each element into an integer. Handle invalid conversions.

values = ["10", "20", "hello", "30", "abc"]
num = []

for value in values :
    try :
        number = int(value)
        
    except ValueError :
        print("invalid value, value")
        
    else :
        num.append(value)
    
    finally :
        print("processed", value)

print("final list" , num)    
                

# Q21. Write a program that accepts a filename and handles FileNotFoundError and other file-related exceptions separately.

file = None

try :
    file = open("data.txt" , "r")
    
    content = file.read()
    
    print("file content : ")
    print(content)

except FileNotFoundError:
    print("file does not exist")

except PermissionError :
    print("permission denied")

except OSError as e :
    print("file operation failed", e)

else :
    print("file read successfully")

finally :
    if file is not None :
       file.close()
       print("file closed")
        
# Q22. Write a program using multiple except blocks where the general exception handler is placed after the specific handlers.


try:
    number = int("hello")

except ValueError:
    print("Value error occurred")

except TypeError:
    print("Type error occurred")

except Exception:
    print("Some other error occurred")

finally:
    print("Cleanup completed")
 
# Why is the order important?
# ValueError and TypeError are subclasses of Exception.
# The ValueError handler will never be selected because the earlier Exception handler already matches it.
# The general handler should therefore come after the specific handlers.

# Q23. Write a program that uses a single except block to handle multiple exception types


try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b

    print("Result:", result)

except (ValueError, ZeroDivisionError) as e:
    print("Operation failed:", e)

finally:
    print("Execution completed")

# The tuple contains multiple exception types.
# Python executes this handler if either exception occurs.
# This is useful when multiple exceptions require the same handling logic.


# Q24. Write a program that performs a division inside try, stores the result, and prints the result inside else. Use finally for cleanup.


def divide_numbers():

    try:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        result = a / b

    except ValueError:
        print("Please enter valid integers")

    except ZeroDivisionError:
        print("Cannot divide by zero")

    else:
        print("Division successful")
        print("Result:", result)

    finally:
        print("Division operation finished")


divide_numbers()

# Level 4 — Advanced execution (Q25–Q32)
# Return, finally, nested blocks and exception propagation.

'''
Concept	                           Meaning
--------------------------------------------------------------------
return in try	                   Returns after finally executes
return in finally	               Overrides an earlier return
Nested try	                       A try block inside another try
Propagation	                       Exception travels to the calling function
raise	                           Manually raises an exception
Custom exception	               User-defined exception class
Exception in finally	           Can override an earlier exception
'''

# Q25. Write a function where try returns 100 and finally prints "Cleanup completed" without changing the returned value.

def test() :
    try :
        return 100
    finally :
        print("cleanup completed")
        
print(test())

# finally executes even when the try block contains a return.

# Q26. Write a function where both try and finally contain return statements. Observe which value is returned.

def test1() :
    try :
        return 10
    finally :
        return 20
        print("successful")

print(test1())

# The return inside finally overrides the return value from try.
# Important: Avoid returning from finally in real programs because it can hide exceptions and unexpected return values.

# Q27. Write a program to handle division and invalid input using nested exception handling.

try :
    a = int(input("enter first number : "))
    try :
        b = int(input("enter second number : "))
        
        result = a / b
        
    except ZeroDivisionError :
        print("cannot divide by zero")
        
except ValueError :
    print("invalid value")

finally :
    print("program completed")
    
# Q28. Write a Python program to demonstrate exception propagation between two functions.

def divide() :
    a = 10
    b = 0
    
    return a / b
    
def calculate() :
    try :
        result = divide()
        print(result)
    
    except ZeroDivisionError :
        print("error caught in calculate()")

calculate()

'''
Explanation step by step
1. Step 1: The calculate() function is called.
2. Step 2: Inside calculate(), the divide() function is called.
3. Step 3: The divide() function tries to divide 10 by 0.
4. Step 4: Python raises ZeroDivisionError. The divide() function does not have an exception handler.
5. Step 5: The exception propagates back to calculate().
6. Step 6: The except ZeroDivisionError block catches the exception and prints the message.
'''

'''
Exception propagation means an exception moves from one function to another until it is handled by an appropriate except block.
In simple words:
When an error occurs inside a function and that function does not handle the error, Python sends the exception back to the function that called it.
If no function handles the exception, the program terminates with an error.
'''

# Q29. Write a Python program to demonstrate how to raise a new exception inside an except block.

try :
    num = int("hello")

except ValueError :
    print("invalid conversion")
    raise ValueError("a valid number is required")


# Q30. Create three functions where an exception occurs in the third function and is handled by the first function. Use finally in all three functions.

# The finally blocks execute while the exception propagates back through the functions. The exception is ultimately handled by function1().

'''
Step-by-step explanation
1. function1() starts executing and calls function2().
2. function2() starts executing and calls function3().
3. function3() tries to divide 10 by 0, so a ZeroDivisionError occurs.
4. The finally block of function3() executes.
5. The exception propagates to function2(). Its finally block executes.
6. The exception propagates to function1().
7. The except block of function1() catches the exception.
8. Finally, the finally block of function1() executes.
'''

def function1():
    try:
        print("Inside function1")
        function2()

    except ZeroDivisionError:
        print("Exception handled in function1")

    finally:
        print("Finally block of function1")


def function2():
    try:
        print("Inside function2")
        function3()

    finally:
        print("Finally block of function2")


def function3():
    try:
        print("Inside function3")
        result = 10 / 0

    finally:
        print("Finally block of function3")


function1()

'''
Inside function1
Inside function2
Inside function3
Finally block of function3
Finally block of function2
Exception handled in function1
Finally block of function1
'''

# Q31. Write a program where the inner except block does not handle the exception, but the outer except block handles it.

try:
    print("Outer try block")

    try:
        num = 10 / 0
    except ValueError:
        print("Inner except block")

except ZeroDivisionError:
    print("Outer except block handles the exception")
    
# Q32. Write a function where an exception is raised inside the except block. Use finally and an outer exception handler to handle the new exception.

def example():
    try:
        num = 10 / 0

    except ZeroDivisionError:
        print("Original exception handled")
        raise ValueError("New exception raised inside except block")

    finally:
        print("Finally block executed")


try:
    example()

except ValueError as e:
    print("Outer exception handler:", e)
    
# . Multiple functions with exception handling
# - Write a Python program using two functions:
# - get_number() should accept a number from the user and convert it into an integer.
# - calculate_square() should calculate the square of the given number.
# - Use exception handling to handle invalid input.
# - Use the finally block to display "Program completed" whether an exception occurs or not.

def get_number():
    return int(input("Enter a number: "))


def calculate_square(num):
    return num * num

try:
    number = get_number()
    result = calculate_square(number)
    print("Square:", result)

except ValueError:
    print("Please enter a valid integer")

finally:
    print("Program completed")
    
#  Advanced challenge – Bank withdrawal using custom exceptions
# Question: Write a Python program to create a simple bank withdrawal system using exception handling and a custom exception.

# Requirements:
# 1. Create a custom exception named InsufficientBalanceError.
# 2. Accept the account balance from the user.
# 3. Accept the withdrawal amount from the user.
# 4. Raise a ValueError if the withdrawal amount is negative.
# 5. Raise InsufficientBalanceError if the withdrawal amount is greater than the account balance.
# 6. If the withdrawal is successful, subtract the amount from the balance and display the remaining balance.
# 7. Handle both exceptions separately.
# 8. Use the finally block to display "Transaction completed".

class InsufficientBalanceError(Exception):
    pass


try:
    balance = float(input("Enter balance: "))
    amount = float(input("Enter withdrawal amount: "))

    if amount < 0:
        raise ValueError("Amount cannot be negative")

    if amount > balance:
        raise InsufficientBalanceError(
            "Insufficient account balance"
        )

    balance -= amount

    print("Withdrawal successful")
    print("Remaining balance:", balance)

except ValueError as e:
    print("Invalid input:", e)

except InsufficientBalanceError as e:
    print("Transaction failed:", e)

finally:
    print("Transaction completed")
    
'''
Output 1 (successful withdrawal):

Enter balance: 5000
Enter withdrawal amount: 2000
Withdrawal successful
Remaining balance: 3000.0
Transaction completed

Output 2 (insufficient balance):

Enter balance: 5000
Enter withdrawal amount: 6000
Transaction failed: Insufficient account balance
Transaction completed

Output 3 (negative withdrawal):

Enter balance: 5000
Enter withdrawal amount: -500
Invalid input: Amount cannot be negative
Transaction completed
'''
# Level 5 — Tricky scenarios (Q33–Q40)
# Exception overriding, custom exceptions and edge cases.

# Q33. Write a program where the try block raises ValueError, but the finally block raises TypeError. Observe which exception propagates.

try :
    print("inside try block")
    raise ValueError("this is valueError")

except ValueError:
    print("this is typeError")

finally :
    print("inside finally block")
    raise TypeError("this is TypeError")


# Q34. Write a function where try returns one value, except returns another value, and finally prints a cleanup message.

def check_number() :
    try :
        res = 10 / num
        return res

    except ZeroDivisionError :
        print("cannot divide by zero")
    
    finally :
        print("cleanup completed")

print(check_number(5))

# Concept: The finally block executes regardless of whether the function returns from try or except.
    
# Q35. Write a function where try and finally both return different values. Test what happens when an exception also occurs.

# Concept: A return inside finally overrides a pending return from try or except. It can also suppress an exception that would otherwise propagate.

# Important: Avoid returning from finally in real applications because it can hide exceptions and make debugging difficult.


def test_function():
    try:
        print("Inside try block")
        raise ValueError("Something went wrong")
        return "Try return"

    except ValueError:
        print("Exception caught")
        return "Except return"

    finally:
        print("Inside finally block")
        return "Finally return"

result = test_function()
print("Returned value:", result)

# Q36. Create a custom exception called InvalidAgeError. Raise it when the entered age is below 18.

class InvalidAgeError(Exception) :
    pass

try :
    age = int(input("enter your age :"))
    
    if age < 18 :
        raise InvalidAgeError(" age must be 18 or above ")
    
    print("you are eligible")
    
except InvalidAgeError as e:
    print("invalid age : ", e)

except ValueError :
    print("please enter a valid number")    


# Q37. Create a custom exception called InsufficientBalanceError. Build a bank withdrawal program that raises it when the withdrawal amount exceeds the account balance.

class InsufficientBalanceError(Exception) :
    pass

Ac_balance = 50000

try :
    amount = int(input("Enter withdrawl amount :"))
    
    if amount <= 0 :
        raise ValueError("Amount must be greater than zero")
    if amount > Ac_balance :
        raise InsufficientBalanceError("Insufficient account balance")
   
    Ac_balance = amount - Ac_balance
    
    print("withdrwal successful")
    print("remaining balance", Ac_balance)
    
except InsufficientBalanceError as e :
    print("bank error : ", e)

except ValueError as e :
    print("invalid amount", e)

# Concept: Custom exceptions are useful when built-in exceptions do not clearly describe a business rule. 

# Q38. Write a program where an exception occurs in the inner try block, gets caught by the inner except block, and another exception is raised inside that except block. Handle it in the outer except block.


try:
    print("Outer try block started")

    try:
        print("Inner try block started")
        raise ValueError("Original error")

    except ValueError as e:
        print("Inner except:", e)

        raise TypeError("New error raised inside except")

except TypeError as e:
    print("Outer except:", e)

print("Program completed")

#  Concept: Exceptions raised inside an except block can propagate to an outer exception handler. This is called exception propagation.

# Q39. Write a program where a return statement is executed inside try, but finally modifies a variable before the function returns. Observe whether the returned value changes.

# Concept: Modifying a variable in finally does not change a return value that has already been evaluated.

# Important distinction: If you return a mutable object, such as a list, and modify that same object inside finally, the returned object can reflect the modification.


def test():
    num = 10

    try:
        print("Inside try")
        return num

    finally:
        num = 50
        print("Inside finally")
        print("Modified num:", num)

result = test()

print("Returned value:", result)


# Q40. Write a program with nested try-except-finally blocks where both inner and outer finally blocks must execute even when an exception propagates.

# Concept: Nested finally blocks execute as control leaves their corresponding try statements, even when an exception propagates to an outer block.

try:
    print("Outer try started")

    try:
        print("Inner try started")

        raise ValueError("Something went wrong")

    except TypeError:
        print("Inner except block")

    finally:
        print("Inner finally block")

except ValueError as e:
    print("Outer except:", e)

finally:
    print("Outer finally block")
    
# Level 6 — Real-world and interview challenges (Q41–Q48)
# Apply exception handling to practical programming situations.


# Q41. Banking application

# Create a banking application with:
# - Deposit functionality.
# - Withdrawal functionality.
# - Invalid amount handling.
# - Insufficient balance exception.
# - Finally block for transaction cleanup.

class bankAccount() :
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount) :
        try :
            if amount < 0 :
                raise ValueError("invalid deposit amount")
            
            self.balance += amount
            print("deposit successful")
        
        except ValueError :
            print("error")
        
        finally:
            print("Deposit transaction completed")
    
    def withdraw(self, amount):
        try :
            if amount < 0 :
                raise ValueError("invalid withdrwal amount")
            
            if amount > self.balance :
                raise InsufficientBalanceError("insufficient balance")
       
        except (ValueError,InsufficientBalanceError) as e :     
            print("error :", e)
            
        finally:
            print("Withdrawal transaction completed")
            
account = bankAccount(5000)

try:
    amount = float(input("Enter deposit amount: "))
    account.deposit(amount)

    amount = float(input("Enter withdrawal amount: "))
    account.withdraw(amount)

except ValueError:
    print("Please enter a valid number")

finally:
    print("Banking session ended")

account.show_balance()

  
# Q42. File management system

# Create a program that:
# - Opens a file.
# - Reads its contents.
# - Handles missing files.
# - Handles permission-related errors.
# - Ensures the file is closed.


file = None

try:
    file = open("sample.txt", "r")

    content = file.read()

    print("File contents:")
    print(content)

except FileNotFoundError:
    print("Error: File not found")

except PermissionError:
    print("Error: Permission denied")

except OSError as e:
    print("File error:", e)

finally:
    if file is not None:
        file.close()
        print("File closed")

    print("File operation completed")
    
# Q43. Student marks management

# Create a program that:
# - Accepts marks for five subjects.
# - Converts inputs into integers.
# - Handles invalid inputs.
# - Rejects marks outside the range 0–100 using a custom exception.
# - Calculates the percentage.


class InvalidMarksError(Exception):
    pass

try:
    marks = []

    for i in range(1, 6):
        mark = int(input(f"Enter marks for subject {i}: "))

        if mark < 0 or mark > 100:
            raise InvalidMarksError(
                "Marks must be between 0 and 100"
            )

        marks.append(mark)

    total = sum(marks)

    percentage = total / 5

    print("Total marks:", total)
    print("Percentage:", percentage, "%")

except ValueError:
    print("Error: Please enter integer marks")

except InvalidMarksError as e:
    print("Invalid Marks:", e)

finally:
    print("Marks processing completed")
    
# Q44. Calculator with exception propagation

# Create three functions:
# - get_input()
# - calculate()
# - main()
# Raise exceptions in the appropriate functions and handle them in main.


def get_input():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    operator = input("Enter operator (+, -, *, /): ")

    return num1, num2, operator

def calculate(num1, num2, operator):

    if operator == "+":
        return num1 + num2

    elif operator == "-":
        return num1 - num2

    elif operator == "*":
        return num1 * num2

    elif operator == "/":
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero")

        return num1 / num2

    else:
        raise ValueError("Invalid operator")

def main():

    try:
        num1, num2, operator = get_input()

        result = calculate(num1, num2, operator)

    except ValueError as e:
        print("Input Error:", e)

    except ZeroDivisionError as e:
        print("Math Error:", e)

    else:
        print("Result:", result)

    finally:
        print("Calculator closed")

main()

# Q45. Database connection simulation

# Create a program that:
# - Establishes a simulated database connection.
# - Performs a database operation.
# - Handles connection errors.
# - Handles query errors.
# - Closes the connection using finally.


class DatabaseConnectionError(Exception):
    pass

class DatabaseQueryError(Exception):
    pass

connection = None

try:
    print("Connecting to database...")

    connection = True

    if not connection:
        raise DatabaseConnectionError(
            "Unable to connect to database"
        )

    print("Database connected successfully")

    query = input("Enter query: ")

    if query == "":
        raise DatabaseQueryError("Query cannot be empty")

    if query != "SELECT":
        raise DatabaseQueryError("Invalid query")

    print("Executing query...")
    print("Query executed successfully")

except DatabaseConnectionError as e:
    print("Connection Error:", e)

except DatabaseQueryError as e:
    print("Query Error:", e)

finally:
    if connection:
        print("Closing database connection")
        connection = None

    print("Database operation completed")
    
# Q46. ATM simulation

# Create an ATM program with:
# - PIN validation.
# - Balance checking.
# - Withdrawal.
# - Custom exceptions for invalid PIN and insufficient balance.
# - Cleanup using finally.


class InvalidPINError(Exception):
    pass

class InsufficientBalanceError(Exception):
    pass

correct_pin = "1234"
balance = 10000

try:
    pin = input("Enter your ATM PIN: ")

    if pin != correct_pin:
        raise InvalidPINError("Incorrect ATM PIN")

    print("PIN verified successfully")

    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        raise ValueError("Invalid withdrawal amount")

    if amount > balance:
        raise InsufficientBalanceError(
            "Insufficient account balance"
        )

    balance -= amount

    print("Please collect your cash")
    print("Remaining balance:", balance)

except InvalidPINError as e:
    print("ATM Error:", e)

except InsufficientBalanceError as e:
    print("ATM Error:", e)

except ValueError as e:
    print("Input Error:", e)

finally:
    print("Please collect your card")
    print("ATM session closed")
    
# Q47. Retry mechanism

# Write a program that:
# - Accepts a number from the user.
# - Handles invalid input.
# - Allows a maximum of three attempts.
# - Uses exception handling for invalid inputs.
# - Prints a final message after all attempts.


max_attempts = 3

for attempt in range(1, max_attempts + 1):

    try:
        num = int(input("Enter a number: "))

        print("Valid number entered:", num)
        break

    except ValueError:
        print("Invalid input! Please enter an integer.")

        print("Attempts remaining:", max_attempts - attempt)

else:
    print("Maximum attempts reached.")
    print("You failed to enter a valid number.")
    
print("Program completed")

# Q48. Complete exception handling challenge

# Create a student management system that:
# - Accepts student details.
# - Validates student age and marks.
# - Uses custom exceptions.
# - Handles multiple exception types.
# - Uses nested try-except blocks.
# - Uses else for successful operations.
# - Uses finally for cleanup.
# - Demonstrates exception propagation between functions.


class InvalidAgeError(Exception):
    pass

class InvalidMarksError(Exception):
    pass

def get_student_details():

    name = input("Enter student name: ")

    age = int(input("Enter student age: "))

    if age < 18:
        raise InvalidAgeError(
            "Student age must be 18 or above"
        )

    return name, age

def get_marks():

    marks = []

    for i in range(1, 4):

        mark = int(input(f"Enter marks for subject {i}: "))

        if mark < 0 or mark > 100:
            raise InvalidMarksError(
                "Marks must be between 0 and 100"
            )

        marks.append(mark)

    return marks

def main():

    print("Student Management System")

    try:
        try:
            name, age = get_student_details()

            print("Student details accepted")

        except ValueError:
            print("Error: Age must be an integer")
            raise

        else:
            print("Age validation successful")

        try:
            marks = get_marks()

        except ValueError:
            print("Error: Marks must be integers")
            raise

        else:
            print("Marks validation successful")

        percentage = sum(marks) / len(marks)

        print("\nStudent Details")
        print("Name:", name)
        print("Age:", age)
        print("Percentage:", percentage, "%")

    except InvalidAgeError as e:
        print("Age Error:", e)

    except InvalidMarksError as e:
        print("Marks Error:", e)

    except ValueError as e:
        print("Input Error:", e)

    else:
        print("Student record saved successfully")

    finally:
        print("Student management process completed")

main()

