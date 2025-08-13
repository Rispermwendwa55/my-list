my_list=[]
# Created an empty list 
my_list.append(10)
my_list.append(20) 
my_list.append(30)
my_list.append(40)
# Appending elements to the list
print(my_list)
# Output the list
my_list.insert(1, 15)
print(my_list)
# Inserting an element at index 1
list=[50, 60, 70]
my_list.extend(list)
# Extending the list with another list  
print(my_list)
# Output the extended list
my_list.remove(70)
print(my_list)
# Removing an element from the list
my_list.sort()
print(my_list)  
# Sorting the list
print(my_list.index(30))