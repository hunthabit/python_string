my_tuple = ("a", 'b', 'c', 'd')
print("Original tuple", my_tuple)

modified_tuple = ('f') + my_tuple[1]
print("New modified tuple", modified_tuple)

modified_new_tuple = my_tuple[:2] + my_tuple[3:]
print("\ntuple after deletion", modified_new_tuple)

#selfdrive
home_decoration = ('lights', 'Wall art', ' chandelier')
print("\nhome docoration list 1", home_decoration)
update_list = ('Ceiling') + home_decoration[-1]
print("\nHome decoration list", update_list)

