# Structural Pattern Matching (match-case).


# Q1: Basic Value Matching & Default Wildcard (_)
# Problem: Return the meaning of an HTTP status code using match.

status_code = 404

match status_code :
    case 200 :
        print("OK")
    case 404 :
        print("not found")
    case 500 :
        print("server error")
    case _:
        print("unknown status")
        
# ---------------------------------------------------------------------------------
    
# Q2: Combining Patterns with OR (|)
# Problem: Classify a day of the week into a weekday or weekend.

day = "Monday"

match day :
    case "Monday" | "Tuesday" | "wednesday" | "Thursday" | "Friday" :
        print("weekday")
    case "Saturday" | "Sunday" :
        print("Weekend")
    case _:
        print("invalid day")

# -----------------------------------------------------------------------------

# Q3: Matching Tuples & Unpacking Coordinates
# Problem: Identify where a (x, y) point sits on a 2D graph.

point = (0,7)

match point :
    case (0, 0) :
        print("origin")
    case (0, y) :
        print(f"on y-axis at y={y}")
    case (x, 0):
        print(f"on x-axis at x={x}")
    case (x, y) :
        print(f"point at ({x}{y}) ")
        
# ----------------------------------------------------------------------------

# Q4: Adding Conditional Guards (if) inside Cases
# Problem: Categorize a (x, y) point into Quadrant 1 or Quadrant 3 using a guard clause.

coord = (-4, -9)

match coord :
    case (x, y) if x > 0 and y > 0 :
        print("lies in this Quadrant I")
    case (x, y) if x < 0 and y < 0:
        print("lies in this Quadrant III")
    case _:
        print("lies in other Quadrant")


# ------------------------------------------------------------------------------------------

# Q5: Matching Dictionaries (API Payloads)
# Problem: Process different incoming JSON-style dictionary events.

event = {"type": "purchase", "amount": 120}

match event :
    case {"type" : "purchase","user" : name}:
        print(f"{name}logged in")
    case {"type" : "purchase","amount": total} :
        print(f"processed ${total} order")
    case _:
        print("ignored event")
        