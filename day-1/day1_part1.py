# url: https://adventofcode.com/2026/day/1
# As the advent of code page says to break down the problem and solve so I will be following that approach
# So here I will make use of lists , 1)arranging the numbers in list format, 2)listing down the common ids, 3)multiplying those ids

# multi-line strings
from pydoc import ModuleScanner
# raw_num = """
# 57
# 57
# 55  
# 57
# 76
# 78
# 57
# 45
# 43
# 78
# 43
# 76
# 43
# 78
# 57
# 45
# 57
# 76
# 43
# 43
# 76

# """

# #step1 1)arranging the numbers in list format

# num_list = raw_num.split() 

# # list comprehension 
# num_list_with_commas = [int(x) for x in num_list]

# print(num_list_with_commas)


# #step2 2)listing down the common ids

# from collections import Counter

# count= Counter(num_list_with_commas)
# print(count)

# items = list(count.elements())  
# print(items)               # preserves original order [57, 57, 57, 57, 57, 57, 55, 76, 76, 76, 76, 78, 78, 78, 45, 45, 43, 43, 43, 43, 43]

# for x in count: 
#     print(x)               # preserves order of original list 

# print(count.most_common(3))

# common_ids = count.most_common(3)
# print(list(common_ids))  # till here it works print the first 3 most common ids, this is basically list of tuples


# numbers = [x[0] for x in common_ids]  # accessing first element of tuple index 0
# print(numbers)

# # step3 multiplying those ids
# import math
# result = math.prod(numbers)
# print(result)

# # print(list(common_ids.keys()))    # doesn't print the keys of 








#using input file is remaining, I will implement the file opening, reading and getting the result logic
f = open ("input.txt")
# print(f.read())

raw_num = f.read()
print(type(raw_num))

#step1 1)arranging the numbers in list format

num_list = raw_num.split() 

# list comprehension 
num_list_with_commas = [int(x) for x in num_list]

print(num_list_with_commas)


#step2 2)listing down the common ids

from collections import Counter

count= Counter(num_list_with_commas)
print(count)

items = list(count.elements())  
print(items)               # preserves original order [57, 57, 57, 57, 57, 57, 55, 76, 76, 76, 76, 78, 78, 78, 45, 45, 43, 43, 43, 43, 43]

for x in count: 
    print(x)               # preserves order of original list 

print(count.most_common(3))

common_ids = count.most_common(3)
print(list(common_ids))  # till here it works print the first 3 most common ids, this is basically list of tuples


numbers = [x[0] for x in common_ids]  # accessing first element of tuple index 0
print(numbers)

# step3 multiplying those ids
import math
result = math.prod(numbers)
print(result)