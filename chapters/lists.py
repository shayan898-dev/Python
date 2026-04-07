#List's method change the orignal list and return a new list
# All the Lists
string_list = ["shayan" , "daniyal" , "subhan" , "shuban" , "mustafa"]
number_list = [1,2,4,89.9,8988,12.9]

#Reverse method
number_list.reverse() #reverse all the numbers in the list

#sort method
number_list.sort() #sort the list accendingly
print(number_list)

#extend method
string_list.extend(number_list)
print(string_list)

#insert method
number_list.insert(1 , 9.1) #add the value (after) on that index (before)
print(number_list)

#remove method
number_list.remove(9.1) #Removes the first item that equals to the parameter
print(number_list)

#pop method
value_index = number_list.pop(0) #remove the value at that index and return value of that index
print(number_list)
print(value_index)

#index method
list_item_index = number_list.index(2) #Returns the index of the first item that equals x.
print(number_list)

#copy method
number_list_copy = number_list.copy()
string_list_copy = string_list.copy()
print(number_list_copy)
print(string_list_copy)

#clear method
number_list_copy.clear()
print(number_list_copy)
