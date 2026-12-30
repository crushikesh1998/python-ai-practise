#check even or odd
def evenodd(i):
    if i%2 == 0:
        print('number id even')
    else:
        print('number is odd')
    return i
result = evenodd(3)
print(result)

#Find the largest and smallest among three numbers.
def largestsmallest(a,b,c):
    if a <= b and a <= c:
        print('a is smallest')
    elif b <= a  and b <= c:
        print('b is smallest')
    else:
        print('c is smallest')

    if a >= b and a >= c:
        print('a is largest')
    elif b >= a and b >= c:
        print('b is largest')
    else:
        print('c is largest')
    return a,b,c

result2 = largestsmallest(10,20,4)

print(result2)

#check weather the given number is prime or not

def isprime(n):
    if n <= 1:
        return False
    for i in range(2,int(n*0.5) +1):
        if n % i ==0:
            return False
        return True

rs = isprime(11)
print(rs)


#Find the factorial of a number.
def factorial(n):
    fact = 1
    for  i in range(1,n+1):
        fact *= i

    return fact

rs4 = factorial(4)
print(rs4)

#Print the Fibonacci series up to N terms.
def fib(n):
    if n == 0:
        return []
    if n == 1:
        return [0]
    series =[0,1]
    for _ in range(2,n ):
        next  = series[-1] + series[-2]
        series.append(next)
    return series

rs = fib(4)
print(rs)

#Check whether a number is an Armstrong number

def is_armstrong(n):
    if n < 0:
        return False
    
    digits = str(n)
    power = len(digits)
    
    # Calculate the sum of each digit raised to the power of the total number of digits
    total_sum = sum(int(digit) ** power for digit in digits)
    
    return total_sum == n

# Example usage:
number = 153
if is_armstrong(number):
    print(f"{number} is an Armstrong number.")
else:
    print(f"{number} is not an Armstrong number.")



#Reverse a string without using slicing.
def revstr(s):

    rev =''


    for  str in s:
        rev =str +rev

    return rev

strings = revstr('Hello')
print(strings)


def  ispalindrome(s):
    str = "".join(char.lower() for char in s if char.isalnum())

    left = 0
    right = len(str) - 1 

    while left < right:
        if str[left] != str[right]:
            return False
        left += 1
        right -= 1
    return True



#Count vowels and consonants in a string.



def count_vowels_and_consonants(s):
    vowels = "aeiouAEIOU"
    vowel_count = 0
    consonant_count = 0
    
    for char in s:
        if char.isalpha():
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1
                
    return vowel_count, consonant_count

# Example usage:
text = "Hello World"
vowels, consonants = count_vowels_and_consonants(text)

print(f"Original text: {text}")
print(f"Vowels: {vowels}")
print(f"Consonants: {consonants}")


#Count the frequency of each character in a string.
def frequency_of_character(str):
    frequency ={}
    for char in str:
        frequency[char] = frequency.get(char,0) + 1
    return frequency

text =frequency_of_character('Hello World')
print('numbers are',text)


#Find the first non-repeating character in a string.

def  non_repeating(str):
    freq ={}
    for ch in str:
        freq[ch]  = freq.get(ch,0) + 1
        
    for ch in str:
        if freq[ch] == 1:
            return ch
    return None

non_repeat = non_repeating("Hello")
print('the non repeating characters  at first : ',non_repeat)

#7. Remove duplicate characters from a string.

def remove_duplicates(s):
    seen = set()
    result = []
    
    for char in s:
        if char not in seen:
            seen.add(char)
            result.append(char)
            
    return "".join(result)

# Example usage:
text = "programming"
print(f"Original: {text}")
print(f"Without duplicates: {remove_duplicates(text)}")


#find the second largest from the give list

list01 =[10,20,49,90,499]
highest = 0
second_highest = 0


for i in list01:
    if  i > highest:
        second_highest = highest
        highest = i
    elif i > second_highest and i != highest:
        second_highest = i
print('largest number is  :',highest)
print(f'{second_highest} is the second largest')