def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    # Print input values
    print("input: ",x,y)
    
    # Check if both are numeric
    if not (isinstance(x, (int, float, complex)) and isinstance(y, (int, float, complex))):
      print("Result: error")
      return -1
    
    # Swap without extra variables
    x, y = y, x
    
    # Print swapped values
    print("Result: ",x,y)
    
    return 


# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17


swap("Apple",10)

swap(9,17)
