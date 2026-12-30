#Create a list of 5 employee names and print the first, last, and third employee.
employees =["Rahul","Rajiv","Amit","raj","Amisha"]


print(employees[0])
print(employees[-1])
print(employees[2])

#Given numbers = [10, 20, 30, 40, 50], calculate the sum without using the built-in sum() function.

numbers = [10, 20, 30, 40, 50]
summation = 0
for i in numbers:
    summation += i
print(f"total" ,summation)


#Find the largest number in a list without using max().
largest = numbers[0]

for  i in numbers :
    if largest < i:
        largest  = i
print(f"largest value is :{largest}")


#Given [10, 15, 22, 33, 40, 51, 60], count how many numbers are even and odd.

my_lst= [10, 15, 22, 33, 40, 51, 60]
even_number_count = 0
odd_number_count = 0

for i in my_lst:
    if  i % 2 == 0:
        even_number_count  +=  1
    else :
        odd_number_count += 1
print(f"Even Number count is {even_number_count}")
print(f"odd Number count is {odd_number_count}")


#Given [10, 20, 10, 30, 20, 40], create a new list without duplicate elements while preserving the original order.

my_list =[10, 20, 10, 30, 20, 40]

new_list = []

for i in my_list:
    if i not in new_list:
        new_list.append(i)
print(new_list)

#[10,20,30,40,50]

#Find the second-largest unique number in a list without using sort() or sorted().
largest = new_list[0] #0 #10
second_largest = 0 #10
for i in new_list:  #10 20 30
    if i > largest: #10 > 0 #20 >10 T  30 >20 
        second_largest = largest      #sec = 10  20
        largest = i  # larg = 10  20 30
    elif i > second_largest and i != largest:  #10>10 X  #20 >10  # 30 >20 
        second_largest = i #10 #20
print(f"The largest number is  :{largest} and second largest number is  :{second_largest}")


#Reverse [1, 2, 3, 4, 5] without using reverse() or slicing.
unique_list =[]
rev = []
for items in my_list:
    if items  not in unique_list:
        unique_list.append(items)

for item in unique_list:
    rev = [item] + rev
print(rev)


#Given [-10, 20, -5, 0, 15, -2], create three lists: positive, negative, and zero.
list2 = [-10, 20, -5, 0, 15, -2]
positive =[]
negative =[]
zero =[]

for i in list2:
    if i > 0:
        positive.append(i)
    elif i < 0:
        negative.append(i)
    else:
        zero.append(i)
print(positive)
print(negative)
print(zero)

#Given a list of student marks, calculate the average, highest marks, lowest marks,
#  number of passing students (marks >= 40), and number of failing students.
students ={
    "rahul" :[45,90,87],
    "pratik" :[90,87,89],
    "aradhya" :[45,50,45],
    "poonam" :[35,35,40]
}
highest_marks =  0
top_student = ""
lowest_marks = float("inf")
lowest_student = ""
pass_count = 0
fail_count = 0
for name, marks  in students.items():
    if not name or not marks:
        print("Name not exist!! or invalid marks")
        break
    else :
        average = sum(marks) / len(marks)
        print(f"{name}  having aveg :{average :.2f}")
        #calculate higest marks
        if average > highest_marks:
            highest_marks = average
            top_student = name

        if average < lowest_marks  :
            lowest_marks  = average
            lowest_student =name
        if  average >=40 :
            pass_count += 1
        else  :
             fail_count += 1
print(f"{top_student} got highest marks with :{highest_marks :.2f}")
print(f"{lowest_student} got low marks with :{lowest_marks :.2f}")
print(f" pass count :{pass_count}")
print(f"fail count :{fail_count}")

