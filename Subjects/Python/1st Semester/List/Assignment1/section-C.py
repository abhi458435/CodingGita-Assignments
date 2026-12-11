#Section C: Previous Concepts + Lists
# Q10. Separate Even and Odd Values into Two Lists
# numbers = [3, 8, 1, 6, 9, 4]
# even_list=[]
# odd_list=[]
# for i in range(0,len(numbers)):
#     if(numbers[i]%2==0):
#         even_list+=[int(numbers[i])]
#     else:
#         odd_list+=[int(numbers[i])]
# print(even_list)
# print(odd_list)
    
#Q11. Find the Largest and Smallest Elements
# numbers = [14, 5, 29, -3, 18, 10]
# largest=0
# smallest=100
# for i in range(0,len(numbers)):
#     if(numbers[i]>largest):
#         largest=numbers[i]
#     if(numbers[i]<smallest):
#         smallest=numbers[i]
# print("Largest:",largest)
# print("Smallest:",smallest)

#Q12. Check Whether a List Is a Palindrome
# first = [1, 2, 3, 2, 1]
# second = [1, 2, 2, 3]
# print(first[0:5]==first[-1:-6:-1])
# print(second[0:4]==second[-1:-5:-1])

#Q13. Compare Two Lists
# first = [10, 20, 30, 40]
# second = [10, 20, 30, 40]
# third = [10, 20, 40, 30]
# print(first==second)
# print(first==third)
# print(second==third)

#Q14. Understand Equality and Identity
# first = []
# second = []
# third = first
# print(first==second)
# print(first is second)
# print(first==third)
# print(first is third)

#Q15. Create a List Without Duplicate Values
# numbers = [2, 4, 2, 5, 4, 6, 5, 7]

# numbers = [2, 4, 2, 5, 4, 6, 5, 7]

# unique_numbers = []

# for num in numbers:
#     if num not in unique_numbers:
#         unique_numbers = unique_numbers + [num]

# print("Original list:", numbers)
# print("List without duplicates:", unique_numbers)

