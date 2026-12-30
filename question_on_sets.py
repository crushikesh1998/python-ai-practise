set1 = {1,2,3,4,5}
print(set1)

# [10, 20, 10, 30, 20, 40, 50]
my_list = [10, 20, 10, 30, 20, 40, 50]

new_list  =set(my_list)
print(new_list)


# Given two sets, find their union.
set2 ={4,5,6,7,8}
unions = set1.union(set2)
print(unions)

# . Given two sets, find their intersection.
intersect = set1.intersection(set2)
print(intersect)

# 5. Find the difference between two sets
diifeer = set1.difference(set2)
print(diifeer)

# Check whether {1, 2} is a subset of {1, 2, 3, 4, 5}.
set3 ={1, 2}
set4 ={1, 2, 3, 4, 5}

checked = set3.issubset(set4)
print(checked)

# Given two lists of students enrolled in Python and SQL courses, 
# identify students enrolled in both courses and students enrolled in only one course.

list1 = []