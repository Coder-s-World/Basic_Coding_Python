# 1. Lists (list)
# Lists are ordered, mutable sequences that can hold mixed data types and allow duplicates.

# Q1: Indexing, Negative Indexing, and Slicing
# Problem: Extract the first item, the last item, and the middle three items from a list.

nums = [10, 20, 30, 40, 50]

first_item = nums[0]
last_item = nums[-1]
middle_items = nums[1:-1]

print(first_item, last_item, middle_items)

# ------------------------------------------------------------------------------


# Q2: Adding & Removing Elements (append, insert, pop, remove)
# Problem: Modify a task queue by adding to the end, inserting at index 1, removing a specific value, and popping the last item.

tasks = ["Email", "Code", "Test"]

add_end = tasks.append("deploy") ; 
add_first_index = tasks.insert(1,"standup") 
remove_specific_value = tasks.remove("Code")
remove_last = tasks.pop()

print("Remaining:", tasks, "| Popped:", remove_last)

# Explanation: .remove(val) deletes by value (and raises ValueError if missing), whereas .pop(idx) deletes and returns by index (defaulting to -1).

# -------------------------------------------------------------------------------

# Q3: Sorting In-Place (.sort()) vs. Creating a New Sorted List (sorted())
# Problem: Sort scores in descending order without destroying the original list, then sort a copy in-place.

scores = [88, 95, 72, 91]

desc_scores = sorted(scores, reverse=True)  # Returns a new list
print("Original:", scores)
print("New descending:", desc_scores)

scores.sort()    # Modifies 'scores' directly, returns None
print("Sorted in-place:", scores)


# sort() returns None.
# This is because sort() modifies the original list instead of returning a new one.

# - sort() = Modify the existing list.
# - sorted() = Give me a new sorted list.

# -------------------------------------------------------------------------------

# Q4: List Comprehension (Transform + Filter)
# Problem: Create a list of squares for only the even numbers from 1 to 6.

list_square = []

for i in range(1,7) :
    if i % 2 == 0 :
        square = i ** 2
        list_square.append(square)
print(list_square)

# -------------------------------------------------------------------------------

# Q5: Shallow Copy Trap (= vs. .copy())
# Problem: Show why assigning b = a links both variables to the same list, and how .copy() prevents unintended edits.

a = [1, 2, 3]
alias = a          # Points to the exact same list in memory
clone = a.copy()   # Creates an independent shallow copy

alias.append(99)
print("a:", a)
print("clone:", clone)

# -----------------------------------------------------------------------------

# Tuples (tuple)
# Tuples are ordered, immutable sequences. Once created, elements cannot be added, removed, or reassigned.

# Q1: Tuple Creation & Single-Element Comma Gotcha
# Problem: Create a single-element tuple and verify its type.

not_tuple = (42)
tuple_real = (42,)

print(type(not_tuple),type(tuple_real))

# Explanation: Parentheses alone are used for math grouping; Python recognizes a 1-item tuple strictly by the trailing comma.

# Q2: Tuple Unpacking & Extended Unpacking (*)
# Problem: Unpack a student record (name, age, *grades) where grades captures all remaining scores.

record = ("priya", 21 , 89, 94, 91)
name, age, *grade = record

print(f"{name}, {age}, -> grades: {grade}")

# Explanation: *grades collects zero or more leftover elements into a list during unpacking.

# ------------------------------------------------------------------------------

# Q3: Variable Swapping Without a Temporary Variable
# Problem: Swap the values of x and y in one line using tuple packing and unpacking.

x, y = 10, 20
x, y = y, x

print(f"x = {x}, y = {y}")

# ------------------------------------------------------------------------

# Q4: Immutability & Mutable Objects Inside a Tuple
# Problem: Demonstrate that while you cannot reassign a tuple slot, a mutable list inside a tuple can still be modified.

data = ("ID-101", ["Math", "Physics"])

# data[0] = "ID-102"  -> Raises TypeError: 'tuple' object does not support item assignment
data[1].append("CS")  # Allowed! The tuple still holds the exact same list reference

print(data)

# Explanation: A tuple's immutability freezes the references stored in each slot, not the internal state of mutable objects those references point to.

# ------------------------------------------------------------------------------

# Q5: Tuples as Dictionary Keys
# Problem: Use (latitude, longitude) tuples as keys in a dictionary to map coordinates to city names.

locations = {
    (18.62, 73.79): "Pimpri-Chinchwad",
    (19.07, 72.87): "pune"
}

print(locations[(18.62, 73.79)])

# Explanation: Lists cannot be dictionary keys because they are mutable (unhashable), whereas tuples of immutable items are hashable and work natively as keys.

# ---------------------------------------------------------------------------

# Sets (set)
# Sets are unordered collections of unique, hashable elements backed by a hash table for O(1) average lookup speed.

# Q1: Deduplicating a List & Empty Set Gotcha
# Problem: Remove duplicate tags from a list and initialize an empty set properly.

empty_set  = set()

tags = ["python", "api", "python", "data", "api"]
unique_tags = list(set(tags))

print(len(unique_tags), sorted(unique_tags))

# -------------------------------------------------------------------------------

# Q2: Adding & Safely Removing Elements (add, remove, discard)
# Problem: Add an item to a set, then remove an item that might not exist without risking a crash.

action = {"read", "write"}
action.add("walk")
action.discard("jump")
# action.remove("run")

print(sorted(action))

# Explanation: .remove(x) raises KeyError if x is missing; .discard(x) silently ignores missing items.

# ------------------------------------------------------------------------------

# Q3: Mathematical Set Operations (Union, Intersection, Difference)
# Problem: Compare skills required for a job with skills a candidate possesses.

required = {"Python", "SQL", "Docker", "Git"}
candidate = {"Python", "Git", "HTML"}

matched = candidate & required
missing = required - candidate
all_skills = required | candidate 

print(matched, missing, all_skills)

# Explanation: & finds common elements, - finds elements in the left set but not the right, | combines both sets, and ^ (symmetric difference) finds items in either set but not both.

# -----------------------------------------------------------------------------

# Q4: Fast Membership Lookup (O(1))
# Problem: Check if user IDs are in a blocked-users set.

blocked_ids = {104, 209, 315, 488}
incoming_user = 209

if incoming_user in blocked_ids:
    print("Access Denied")

# ----------------------------------------------------------------------------

# Q5: Subset and Superset Checks (issubset / <=)
# Problem: Verify whether a user has all required permissions to run a deployment.

needed = {"build", "deploy"}
user_perms = {"read", "write", "build", "deploy"}

check = needed.issubset(user_perms)
print(check)

# Explanation: A.issubset(B) returns True if every element of A exists inside B

# ----------------------------------------------------------------------------

# Dictionaries (dict)
#  Dictionaries store key: value pairs with unique, immutable keys and $O(1)$ average lookup speed.


# Q1: Safe Key Lookup with .get() vs. Bracket Indexing []
# Problem: Retrieve a user's "phone" number without crashing if the key is missing.

user = {"name": "Ananya", "role": "Engineer"}

retrieve = user.get("phone", "not included")
print(retrieve)

#  Explanation: dict.get(key, default) returns default (or None if omitted) instead of raising KeyError when a key doesn't exist.

# ----------------------------------------------------------------------------


# Q2: Iterating Over Keys, Values, and Items (.items())
# Problem: Loop through a product price dictionary and apply a 10% discount when printing.

price = {"apple" : 100,"banana" : 80,"orange" : 50}

for key, value in price.items():
    dis = value * 10 // 100
    print(f"{key}  : {value * 10 // 100}")
    
# Explanation: .items() yields (key, value) tuples so you can unpack both directly in the for header. (.keys() and .values() iterate over just keys or values).

# ----------------------------------------------------------------------------

# Q3: Updating, Merging (|), and Removing Keys (.pop())
# Problem: Merge two configuration dictionaries and remove a deprecated setting.

defaults = {"theme": "light", "autosave": True, "timeout": 30}
user_prefs = {"theme": "dark", "font_size": 14}

config = defaults | user_prefs # Right side overwrites duplicate keys
remove = config.pop("timeout")
print(config)
print(remove)

# Explanation: The merge operator | (or defaults.update(user_prefs)) combines dictionaries, with newer keys overwriting older ones on conflict.

# -----------------------------------------------------------------------------

# Q4: Frequency Counter Pattern with .get()
# Problem: Count word occurrences in a list cleanly in 3 lines.

votes = ["Alice", "Bob", "Alice", "Charlie", "Alice", "Bob"]
tally = {}

for name in votes:
    tally[name] = tally.get(name, 0) + 1
    
print(tally)

# Explanation: tally.get(name, 0) fetches the current count (or 0 on the first sighting) and adds 1, avoiding if name in tally: boilerplate.

# -----------------------------------------------------------------------------


# Q5: Dictionary Comprehension & Nested Dictionaries
# Problem: Given nested student data, build a new dictionary mapping each student's name to their math score.

students = {
    "S1": {"name": "Kabir", "math": 92},
    "S2": {"name": "Meera", "math": 96}
}

math_scores = {info["name"]: info["math"] for info in students.values()}
print(math_scores)

# Explanation: Dictionary comprehensions {k: v for ...} construct new dictionaries concisely while accessing nested keys via info["math"].