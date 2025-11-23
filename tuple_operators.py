tuple1 = (1, 2, 3)
tuple2 = ('a', 'b', 'c')

# Concatenation (+)
concatenated_tuple = tuple1 + tuple2
print("Concatenated:", concatenated_tuple)

# Repetition (*)
repeated_tuple = tuple1 * 3
print("Repeated:", repeated_tuple)

# Membership (in)
is_present = 'b' in tuple2
print("\nIs 'b' in tuple2?", is_present)

is_absent = 5 in tuple1
print("Is 5 in tuple1?", is_absent)

person_info = ("Alice", 30, "Engineer", "location")
name, age, profession = person_info
print("\nOriginal infomation", person_info)
print("\nname of the person", name)
print("\nAge of the person", age)
print("\nProfession of the person", profession)
print("\nlocation of the person")
