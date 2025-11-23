empty_tuple = ()
print("Empty Tuple", empty_tuple)
print("Type of Empty Tuple", type(empty_tuple))

#tuple with single value
single_element = (50)
print("Value of single element", single_element)
print("Type of Single element", type(single_element))

#multiple elements

multiple_elements = ("apple", 'KIWI', "Banana")
print("\n Fruits in multiple elements", multiple_elements)

#creating tuples from list using tuple constructor

number_list = [1, 2, 3, 4, 5, 6, 7]
number_tuple = tuple(number_list)
print("Value of number from list", number_list)

# Define a sample tuple for accessing elements
my_tuple = ('p', 'y', 't', 'h', 'o', 'n')
print("\nOriginal tuple:", my_tuple)

# Access elements using indexing
print("First element (index 0):", my_tuple[0])
print("Last element (index -1):", my_tuple[-1])

# Access elements using slicing
print("Elements from index 1 to 3:", my_tuple[1:4])
print("Elements from index 2 to the end:", my_tuple[2:])
print("Reverse the tuple:", my_tuple[::-1])