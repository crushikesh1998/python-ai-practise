#Exercise 1. Arithmetic Product and Conditional Logic
#Practice Problem: Write a Python function that accepts two integer numbers. 
# If the product of the two numbers is less than or equal to 1000, return their product; otherwise, return their sum.


def productsum(num1,num2):
    product = num1 * num2
    if product <= 1000:
        return product
    else:
        return num1 + num2

result = productsum(19,20)
print('the result  is ',result)



#Exercise 2. Cumulative Sum of a Range
#Practice Problem: Iterate through the first 10 numbers (0–9).
# In each iteration, print the current number, the previous number, and their sum.


def cumulative(num):
    print('the current number is :',num)
    current_number = 0
    prev = 0
    for i in range(num): #0
        next = current_number + i 
        
        print(f"the current number is {i} the previous   number is {prev} and the sum is {next}")

        prev =i
        current_number = next
    return current_number

res = cumulative(10)
print(res)



#Exercise 3. String Indexing and Even Slicing
#Practice Problem: Display only those characters which are present at an even index number in given string.

def evenindex(char):
    for ch in range(len(char)):
        if ch % 2 == 0:
            print(char[ch])
    return char

result =evenindex('hello')
print(result)

def evenslice(str):
    for ch in range(len(str)):
        ch[0::2]
    return ch

result =evenindex('helu')
print(result)



#Exercise 4. String Slicing and Substring Removal
#Practice Problem: Write a function to remove characters from a string starting from index 0 up to n and return a new string.


def substringremoval(str,i):
    
        res = str[::i]
        return res
result =substringremoval('reactjs',2)
print(result)



#Exercise 5. Variable Swapping (The In-Place Method)
#Practice Problem: Write a program to swap the values of two variables, a and b, without using a third temporary variable.


def swapper(a,b):
    print(f"before swipe a: {a} is b:{b} ")
    a,b =b,a
    print(f"after swipe a: {a} is b:{b} ")
    return a,b

res = swapper(10,20)
print(res)


#Exercise 6. Calculating Factorial with a Loop
#Practice Problem: Write a program that calculates the factorial of a given number (e.g., 5!) using a for loop.

def factorials(num):
    fact = 1
    for i in range(1,num+1):
        fact = fact * i
    return fact

rs = factorials(4)
print(rs)


#Exercise 7. List Manipulation: Add and Remove
#Practice Problem: Create a list of 5 fruits. Add a new fruit to the end of the list, then remove the second fruit (at index 1).
#list =['Apple','banana','litche','orange']
#print('prev list',list)
# list.append('mango')
#print(list)

#remove_last =list.pop()
#print('remove last',remove_last)
 #remove_second =list.pop(1)
# print('remove last',remove_second)


#Exercise 8. String Reversal
#Practice Problem: Write a program that takes a string and reverses it (e.g., “Python” becomes “nohtyP”).

def reverse(str):
    rev = str[::-1]
    print(rev)

results= reverse('hello')
print(results)


#Exercise 9. Vowel Frequency Counter
#Practice Problem: Write a program to count the total number of vowels (a, e, i, o, u) present in a given sentence.

def count_vowels(str):
    count = 0
    vowels = 'aeiou'

    for ch in str:
        if ch in vowels.lower():
            count +=1
    return count
results= count_vowels('hello')
print(results)


#Exercise 10. Finding Extremes (Min/Max) in a List
#Practice Problem: Given a list of integers, find and print both the largest and the smallest numbers.
        
list1 =[1,20,30,2,2,1,333,3000]
smallest= list1[0] 
largest = list1[0] 

for i  in list1:
    if  i > largest:
        largest = i
    if i < smallest:
        smallest = i
print(f'the smallest number is {smallest} and the largest number is {largest}')


minimum = min(list1)
maximum = max(list1)
print(minimum,maximum)



#Exercise 11. Removing Duplicates from a List
#Practice Problem: Write a script that takes a list containing duplicate items and returns a new list with only unique elements

removedup = set(list1)
print(removedup)

new = list(removedup)
print(new)


#without using inbuilt function

print(list1)

new_lst =[]

for i in list1:
    found = False

    for n in new:
        if i == n:
            found = True
            break
    if not found:
        new.append(i)
print(new)