#Topic 4: Reference Behaviour and Shallow Copy
# Q33. Observe Changes Through Two References
# first = [10, 20, 30]
# second = first
# second.append(40)
# print(first)
# print(second)
# print(id(first)==id(second))

#Q34. Create an Independent Copy
# original = [2, 4, 6, 8]
# copied_list=original.copy()
# copied_list.append(10)
# print(original)
# print(copied_list)

#Q35. Observe Shallow Copy with a Nested List
# original = [[1, 2], [3, 4]]
# copied = original.copy()
# original[0].append(5)
# copied[1]=[7,8]
# print(original)
# print(copied)


