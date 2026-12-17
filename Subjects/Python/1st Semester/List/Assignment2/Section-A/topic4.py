#Topic 4: Assignment and Reference Behaviour
#Q7. Assigning One Integer Variable to Another
# a = 10
# b = a

# b += 1
#integers immutable hoti hai 
# print(a)
# print(b)

#Q8. Two Variables Referencing the Same List
# first = [1, 2, 3]
# second = first

# second += [4]

# print(first)
# print(second)
# print(first is second)  #list mutable hoti hai change nahi hoti

# Q9. Changing a Shared List Using append()
# first = [5, 10, 15]
# second = first

# second.append(20)

# print(first)
# print(second)
# print(id(first) == id(second))

#Q10. Creating a Shallow Copy Using copy()
# first = [1, 2, 3]
# second = first.copy()

# second.append(4)

# print(first)
# print(second)
# print(first is second)
# print(first == second)

#Q11. Copying a List and Comparing Object IDs
# first = ["red", "green", "blue"]
# second = first.copy()

# print(first == second)
# print(first is second)
# print(id(first) == id(second))
