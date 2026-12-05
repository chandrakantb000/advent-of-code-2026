
# url: https://adventofcode.com/2026/day/1

# Here we need least common ids so we will tweak the code little bit 

#using input file is remaining, I will implement the file opening, reading and getting the result logic
f = open ("input.txt")
# print(f.read())

raw_num = f.read()
print(type(raw_num))

#step1 1)arranging the numbers in list format

num_list = raw_num.split() 

# list comprehension 
num_list_with_commas = [int(x) for x in num_list]

# print(num_list_with_commas)


#step2 2)listing down the common ids

from collections import Counter

count= Counter(num_list_with_commas)
print(type(count))

# print(type(count.keys()))
# items = list(count.elements())  
# print(items)               # preserves original order [57, 57, 57, 57, 57, 57, 55, 76, 76, 76, 76, 78, 78, 78, 45, 45, 43, 43, 43, 43, 43]


# print(count.most_common(-3))
least_common = count.most_common()[:-4:-1]
print(least_common)

# common_ids = count.most_common(3)
# print(list(least_common))  # till here it works print the first 3 most common ids, this is basically list of tuples


numbers = [x[0] for x in least_common]  # accessing first element of tuple index 0
print(numbers)

# step3 multiplying those ids
import math
result = math.prod(numbers)
print(result)