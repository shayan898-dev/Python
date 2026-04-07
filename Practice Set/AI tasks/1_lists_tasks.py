'''TASK 1'''
inventory = ["bread" , "milk"]
copy_inventory = inventory.copy()
copy_inventory.append("eggs")
print(copy_inventory)
new_items = ["cheese" , "butter"]
copy_inventory.extend(new_items)
print(copy_inventory)
copy_inventory.insert(0 , "apples")
print(copy_inventory)

'''TASK 2'''
colors = ["red", "green", "blue", "green", "yellow"]
colors.remove("green")
print(colors)
removed_item = colors.pop(3)
print(removed_item)
colors.pop(1)
print(colors)
colors.clear()
print(colors)

'''TASK 3'''
grades = ["A", "B", "A", "C", "A", "D", "F"]
a_grades = grades.count("A")
print(a_grades)
index_grades = grades.index("C")
print(index_grades) 
"""TASK 4"""
prices = [45.99, 12.50, 100.00, 5.00, 22.75]
prices.sort()
prices.reverse()
print(prices)
#when you are checking this tell me a question that when i tried #following oppearation it provides me an error:
# sort_prices = prices.sort() (error of null)
# prices.sort().reverse()  (error)
prices.sort()
print(prices)

"""Task 5"""
original_scores = [90, 85, 77]

backup_scores = original_scores.copy()
backup_scores[0] = 100
print(backup_scores)
print(original_scores)


"""TASK 6"""
names = ["Zara", "Abid", "Musa"]
names.sort()
print(names)

"""TASK 7"""
tech_stack = ["Python", "Flask"]
new_teck = ["HTML" , "CSS" , "JS"]
tech_stack.extend(new_teck)
print(tech_stack)

