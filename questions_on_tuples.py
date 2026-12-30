
# 1. Create a tuple containing 5 programming languages and print each element.

programming_languages =("python","cpp","c","java","js")
print(type(programming_languages))

# 2. Create a tuple containing different data types: string, integer, float, and boolean
#  Print each value and its data type.

tuples =("JobId",1000,19.08,True)

for  item in tuples:
    print(f"value {item} : data type :{type(item)}")

# numbers = (10, 20, 30, 20, 40, 20), count how many times 20 appears.
numbers = (10, 20, 30, 20, 40, 20)
count  = 0 
for i in numbers :
    if   i == 20:
        count += 1
print(f"count 20 appears :{count} times")


languages = ("Python", "Java", "JavaScript", "Python", "C++")
find_index = languages.index("JavaScript")
print(find_index)


# Convert a list into a tuple and print both.
my_list = ["rahul","amit",10]

updated_tup = tuple(my_list)
print(updated_tup)
print(my_list)

# . Unpack the tuple employee = ("Rahul", 25, "Python Developer", 50000) into separate variables.

employee = ("Rahul", 25, "Python Developer", 50000)
name,age,role,sal = employee
print(name)
print(age)
print(role)
print(sal)

# 7. Concatenate two tuples and repeat a tuple three times.
tup1 =(10,20,30)
tup2 =(40,50,60)

tup3 = tup1 + tup2
repeat = tup3*3
print(repeat)

maximum = tup3[0]
minimum = tup3[0]
# 8. Given a tuple of numbers, find the maximum and minimum without using built-in functions.
for i in tup3:
    if i > maximum:
         maximum = i 
    if i < minimum:
        minimum = i
print(f"maximum  {maximum}")
print(f"mini  {minimum}")


# 9. Given students = (("Aarav", 85), ("Priya", 92), ("Rohan", 75)), find the student with the highest marks.

students = (("Aarav", 85), ("Priya", 92), ("Rohan", 75))

highesr_mark = students[0][1]
topper = students[0][0]
for name ,marks  in students:
    if marks > highesr_mark: 
        highesr_mark = marks
        topper = name
print(f"highest marks {highesr_mark} and stundent name is  {topper}")

# 10. Create a tuple containing employee details.
#  Write a program that converts it into a dictionary with keys name, age, department, and salary.

employee_detail = (("Rahul",28,"IT",30000),("amit",22,"Finance",400000))
empl =[]
for  name ,age,dept,sal in employee_detail:
    empl.append({
        "name" : name,
        "age" :age,
        "department" :dept,
        "salary":sal
    })

print(empl)



