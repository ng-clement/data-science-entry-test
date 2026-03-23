def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    # Print input list
    print("s: ",s)
    
    # Check if s is a string
    if not isinstance(s, str):
      print("s is not a string")
      return -1
    
    # Rev the string
    s = s[::-1]
    
    # Print result string
    print("s: ",s,"\n")
    
    return


# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"


string_reverse("Hello World")

string_reverse("Python")