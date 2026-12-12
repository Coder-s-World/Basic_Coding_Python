'''
A function is a reusable block of code that takes inputs (parameters), processes them, and sends back a result (return value).

Anatomy of a Function
- Parameters vs. Arguments: Parameters are the variable names in the def line (def add(a, b):); arguments are the actual values passed when calling (add(3, 5)).

- return vs. print(): print() only displays text to the console and leaves the function returning None. return immediately exits the function and hands data back to the caller.

- Multiple Return Values: Returning comma-separated values (return min_val, max_val) actually packs them into a single tuple, which can be unpacked by the caller.

The 4 Types of Parameters :-

Python evaluates parameters in a strict order:

    1.Positional Arguments: Matched strictly by order (greet("Aarav", "Morning")).

    2.Default Parameters: Have fallback values if omitted (def greet(name, time="Day"):). Must come after non-default parameters.

    3.Keyword Arguments: Passed explicitly by name (greet(time="Evening", name="Aarav")), allowing any order.

    4.Arbitrary Arguments (*args and **kwargs):

        *args collects extra positional arguments into a tuple.
        **kwargs collects extra keyword arguments into a dictionary.
'''



# Q1: Default Parameters & Multiple Return Values (Tuple Unpacking)
# Problem: Write a function analyze_numbers(nums, round_to=2) that returns both the sum and average of a list, rounding the average to round_to decimal places.

# In Python, _ is commonly used as a variable name for a value you want to ignore.
# Python automatically packs multiple values separated by commas into a tuple.

# 63 (first value)  -> s = 63
# 21.0 (second value) -> a = 21.0

# Concept	  |  Example	        |   Meaning
# Packing	  |  return total, avg	|   Multiple values become a tuple
# Unpacking	  |  s, a = (63, 21.0)	|   Tuple values go into separate variables

# Python doesn't need you to explicitly write tuple() when returning multiple comma-separated values. It automatically creates a tuple.

def analyze_numbers(nums, round_to=2):
    total = sum(nums)
    avg = (total / len(nums),round_to)
    
    return total, avg

s,a = analyze_numbers([10, 20, 33])
_,a_int = analyze_numbers([10, 20, 33],0)

print(s , a, a_int)

# ------------------------------------------------------------------------------

# Q2: The Mutable Default Argument Trap (Classic Exam/Interview Question)
# Problem: Demonstrate why using =[] as a default parameter causes bugs, and show the proper fix using None.

# Explanation: Default argument values are evaluated once when def executes—not every time the function runs. Always use None as the default for mutable objects (list, dict, set).

def buggy_add(item, cart = []):
    cart.append(item)
    return cart

print(buggy_add("apple"))
print(buggy_add("banana"))

def safe_add(item, cart= None) :
    if cart is None :
        cart = []
    cart.append(item)
    return cart

print(safe_add("apple"))
print(safe_add("banana"))     

# Explanation: Default argument values are evaluated once when def executes—not every time the function runs. Always use None as the default for mutable objects (list, dict, set).


# -----------------------------------------------------------------------------


# Q3: Combining Positional, *args, and **kwargs
# Problem: Build a receipt generator that requires a customer name, accepts any number of item prices (*prices), and any optional metadata (**details).

def print_receipt(cust_name, *price, **details) :
    total = sum(price)
    print("customer name :",cust_name,"\n""Bill_amount : ", total)
    for key, value in details.items():
        print(key ,":", value)
       
print_receipt("mona", 10,10,15,20,contact = 8585124512,table = 4)     

# Explanation: "Rohan" binds to customer, 12.5, 7.5, 5.0 pack into the tuple prices, and payment="UPI", table=4 pack into the dictionary details.

# -------------------------------------------------------------------------------

# Q4: First-Class Functions (Passing Functions as Arguments)
# Problem: Write a higher-order function apply_operation(values, func) that applies any transformation function to every element in a list.

# In Python, you can pass a function as an argument to another function, just like you pass a number or a string.

# A higher-order function is a function that does at least one of these:
# 1. Accepts another function as an argument.
# 2. Returns another function.

def square(x):
    return x ** 2

def apply_operation(values, func):
    return [func(v) for v in values]

print(apply_operation([2, 3, 4], square))
print(apply_operation([2, 3, 4], lambda x: x + 10))
# Output:
# [4, 9, 16]
# [12, 13, 14]

# Explanation: Functions in Python are objects. Passing square (without parentheses ()) passes the function reference itself so apply_operation can invoke it later.

# Q5: Early Return Guard Clauses
# Problem: Write a clean divide(a, b) function that prevents division-by-zero without deep if/else nesting.

def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

print(divide(10, 2))
print(divide(10, 0))

# Output:
# 5.0
# Error: Division by zero


'''
2. Variable Scope: The LEGB Rule
Whenever Python sees a variable name inside a function, it searches four scopes in strict order—known as LEGB:

L — Local: Variables created inside the current function (including its parameters). Destroyed when the function finishes.

E — Enclosing: Variables in outer functions (when a function is nested inside another function).

G — Global: Variables defined at the top level of the script/module.

B — Built-in: Preloaded Python names like len, sum, print, int.

Critical Rule: Inside a function, you can read a Global or Enclosing variable freely, but if you assign to it (x = 10), Python treats x as a brand-new Local variable unless you explicitly declare global x or nonlocal x.
'''
# Q1: Local Shadowing vs. Global Variable
# Problem: Predict what prints inside and outside the function when a local variable shares a name with a global variable.

status = "global online"

def check_status ():
    status = "local offline"
    print("inside : ", status)
check_status()

print("outside : ",status)

# Q2: The UnboundLocalError Trap (Most Tested Scope Question!)
# Problem: Why does incrementing a global counter without global crash, and how do you fix it?

count = 0

def increment():
    global count
    count += 1

increment()
increment()
print("count :",count)

# Explanation: Because count += 1 assigns to count, Python marks count as local during compilation, then crashes when trying to read its value before it has been assigned locally. global resolves this.

# Q3: Enclosing Scope & nonlocal in Nested Functions
# Problem: Create a counter factory function make_counter() where an inner function updates a variable belonging to the outer function.

def make_counter():
    hits = 0  # Enclosing scope for increment()

    def increment():
        nonlocal hits  # Modifies 'hits' in make_counter, not global
        hits += 1
        return hits

    return increment

page_visits = make_counter()
print(page_visits())
print(page_visits())
# Output:
# 1
# 2

# Q4: Full LEGB Resolution Trace
# Problem: Trace which scope each variable comes from in a nested setup.

x = "Global X"

def outer():
    x = "Enclosing X"
    y = "Enclosing Y"

    def inner():
        z = "Local Z"
        print(z)          # L: Found in inner()
        print(y)          # E: Not in inner(), found in outer()
        print(x)          # E: Shadows Global X because outer() is closer
        print(len("hi"))  # B: Built-in function

    inner()

outer()
# Output:
# Local Z
# Enclosing Y
# Enclosing X
# 2

# Explanation: Python stops at the first scope in L -> E -> G -> B where it finds the name, so outer()'s x wins over the global x.

# Q5: Mutating a Global List Without global (Read vs. Rebind)
# Problem: Why can a function .append() to a global list without global, yet cannot reassign items = []?

items = ["Pen", "Book"]

def add_item(new_item):
    items.append(new_item)  # Reading 'items' reference and mutating the object in-place

add_item("Laptop")
print(items)
# Output: ['Pen', 'Book', 'Laptop']


# Explanation: items.append(...) does not reassign the variable name items—it looks up items in Global scope (allowed!) and mutates the list object in memory. global is only needed when using = to rebind the variable name itself.

