

# Creating a tuple
my_tuple = (10, 20, 30, 40, 50)
print("Original tuple:", my_tuple)

# Tuple with different data types
mixed_tuple = (1, "Python", 3.5, True)
print("Mixed tuple:", mixed_tuple)

# Accessing elements
print("First element:", my_tuple[0])
print("Last element:", my_tuple[-1])

# Slicing a tuple
print("Slice (1:4):", my_tuple[1:4])

# Length of tuple
print("Length of tuple:", len(my_tuple))

# Looping through tuple
print("Tuple elements:")
for item in my_tuple:
    print(item)

# Checking element existence
if 30 in my_tuple:
    print("30 is present in tuple")

# Tuple concatenation
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
new_tuple = tuple1 + tuple2
print("Concatenated tuple:", new_tuple)

# Tuple repetition
repeat_tuple = tuple1 * 3
print("Repeated tuple:", repeat_tuple)

# Count and index
numbers = (1, 2, 3, 2, 4, 2)
print("Count of 2:", numbers.count(2))
print("Index of 3:", numbers.index(3))

# Min, Max, Sum
print("Minimum value:", min(numbers))
print("Maximum value:", max(numbers))
print("Sum of values:", sum(numbers))

# Converting list to tuple
my_list = [100, 200, 300]
list_to_tuple = tuple(my_list)
print("List to tuple:", list_to_tuple)

# Nested tuple
nested_tuple = (1, (2, 3), (4, 5))
print("Nested tuple:", nested_tuple)

# Tuple unpacking
a, b, c, d, e = my_tuple
print("Unpacked values:", a, b, c, d, e)

# Tuple is immutable (cannot change value)
print("Tuples are immutable (cannot modify elements)")

print("\n--- End of Tuple Program ---")
