# url: https://adventofcode.com/2026/day/2
# Breaking down: 1)Here we need to use strings and that is clear, 2) next is somehow looping the string roygbv e.g the waypoint pointer should jump from v to r, 3) difference between indexes and storing the values

# a = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
# print(len(a))

# print(a[0])

# x = a.index("o") - a.index("r")
# print(x)


waypoints_sequence = "roygbv"
# print(len(waypoints_sequence))

print("enter the program")
user_input = input()


for x in user_input:
    difference = waypoints_sequence.index(x) - waypoints_sequence.index("r")
    print(difference)                                                # prints proper difference between index but still need to add them.


# x = waypoints_sequence.index(user_input) - waypoints_sequence.index("r")
# print(x)

# for char in waypoints_sequence:
#     print(char)

# print(waypoints_sequence[3])
# print(waypoints_sequence.index("r"))
# x = 
# value= waypoints_sequence.index(x)