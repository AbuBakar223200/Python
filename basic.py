# 1. Print Hello World
print("Hello, World!")

# 2. Sum of Two Numbers
a = 5
b = 3
print(a + b)

# 3. Check Even or Odd
num = 4
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# 4. Find the Largest of Two Numbers
a = 10
b = 20
if a > b:
    print(a)
else:
    print(b)

# 5. Check Prime Number
num = 7
is_prime = True
for i in range(2, num):
    if num % i == 0:
        is_prime = False
        break
if is_prime:
    print("Prime")
else:
    print("Not Prime")

# 6. Find Factorial
n = 5
factorial = 1
for i in range(1, n+1):
    factorial *= i
print(factorial)

# 7. Fibonacci Sequence
n = 5
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()

# 8. Reverse a String
s = "Python"
reversed_s = ""
for char in s:
    reversed_s = char + reversed_s
print(reversed_s)

# 9. Count Vowels in a String
s = "Python Programming"
vowels = "aeiouAEIOU"
count = 0
for char in s:
    if char in vowels:
        count += 1
print(count)

# 10. Find the Length of a String
s = "Hello, World!"
length = 0
for char in s:
    length += 1
print(length)

# 11. Create a List and Append an Item
my_list = [1, 2, 3]
my_list.append(4)
print(my_list)

# 12. Check if Element Exists in List
my_list = [1, 2, 3, 4, 5]
exists = False
for item in my_list:
    if item == 3:
        exists = True
        break
if exists:
    print("Exists")
else:
    print("Does not exist")

# 13. Sum of Elements in List
my_list = [1, 2, 3, 4, 5]
total = 0
for num in my_list:
    total += num
print(total)

# 14. Find Maximum in List
my_list = [1, 5, 3, 9, 2]
maximum = my_list[0]
for num in my_list:
    if num > maximum:
        maximum = num
print(maximum)

# 15. Find Minimum in List
my_list = [1, 5, 3, 9, 2]
minimum = my_list[0]
for num in my_list:
    if num < minimum:
        minimum = num
print(minimum)

# 16. Concatenate Two Lists
list1 = [1, 2, 3]
list2 = [4, 5, 6]
result = list1 + list2
print(result)

# 17. Dictionary Example
person = {"name": "Alice", "age": 25}
print(person["name"])
print(person["age"])

# 18. Check if Key Exists in Dictionary
person = {"name": "Alice", "age": 25}
if "name" in person:
    print("Key exists")
else:
    print("Key does not exist")

# 19. Tuple Example
my_tuple = (1, 2, 3)
print(my_tuple[0])

# 20. While Loop Example
i = 1
while i <= 5:
    print(i)
    i += 1

# Additional Basic Python Examples

# 21. Multiply Two Numbers
a = 5
b = 4
print(a * b)

# 22. Divide Two Numbers
a = 10
b = 2
print(a / b)

# 23. Subtract Two Numbers
a = 8
b = 3
print(a - b)

# 24. Check Positive or Negative Number
num = -4
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

# 25. Square of a Number
num = 7
print(num ** 2)

# 26. Print a Pattern (Right Angle Triangle)
for i in range(1, 6):
    print("*" * i)

# 27. Convert Celsius to Fahrenheit
celsius = 25
fahrenheit = (celsius * 9 / 5) + 32
print(fahrenheit)

# 28. Convert Fahrenheit to Celsius
fahrenheit = 77
celsius = (fahrenheit - 32) * 5 / 9
print(celsius)

# 29. Check if a String is Palindrome
s = "madam"
if s == s[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

# 30. Swap Two Variables
a = 10
b = 20
a, b = b, a
print("a:", a, "b:", b)

# 31. Find the GCD (Greatest Common Divisor) of Two Numbers
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

a = 12
b = 15
print(gcd(a, b))

# 32. Create a Set and Add Elements
my_set = {1, 2, 3}
my_set.add(4)
print(my_set)

# 33. Remove an Element from a Set
my_set = {1, 2, 3, 4}
my_set.remove(3)
print(my_set)

# 34. Create a Simple Function
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")

# 35. Return the Maximum Value from a List Using a Function
def find_max(lst):
    maximum = lst[0]
    for item in lst:
        if item > maximum:
            maximum = item
    return maximum

my_list = [1, 2, 3, 9, 5]
print(find_max(my_list))

# 36. Generate a Random Number (without random module)
import time
time.sleep(1)  # To simulate a delay
print(int(time.time()) % 100)

# 37. String Formatting
name = "Alice"
age = 25
print("My name is", name, "and I am", age, "years old.")

# 38. Convert String to Integer
s = "123"
num = int(s)
print(num)

# 39. Convert Integer to String
num = 456
s = str(num)
print(s)

# 40. Check if a Number is Divisible by 3 and 5
num = 15
if num % 3 == 0 and num % 5 == 0:
    print("Divisible by 3 and 5")
else:
    print("Not Divisible by 3 and 5")



#with built in 

# 1. Print Hello World
print("Hello, World!")

# 2. Sum of Two Numbers
a = 5
b = 3
print(a + b)

# 3. Check Even or Odd
num = 4
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# 4. Find the Largest of Two Numbers
a = 10
b = 20
print(max(a, b))

# 5. Check Prime Number
num = 7
is_prime = True
for i in range(2, num):
    if num % i == 0:
        is_prime = False
        break
print("Prime" if is_prime else "Not Prime")

# 6. Find Factorial
import math
n = 5
print(math.factorial(n))

# 7. Fibonacci Sequence
n = 5
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()

# 8. Reverse a String
s = "Python"
print(s[::-1])

# 9. Count Vowels in a String
s = "Python Programming"
vowels = "aeiouAEIOU"
count = sum(1 for char in s if char in vowels)
print(count)

# 10. Find the Length of a String
s = "Hello, World!"
print(len(s))

# 11. Create a List and Append an Item
my_list = [1, 2, 3]
my_list.append(4)
print(my_list)

# 12. Check if Element Exists in List
my_list = [1, 2, 3, 4, 5]
print("Exists" if 3 in my_list else "Does not exist")

# 13. Sum of Elements in List
my_list = [1, 2, 3, 4, 5]
print(sum(my_list))

# 14. Find Maximum in List
my_list = [1, 5, 3, 9, 2]
print(max(my_list))

# 15. Find Minimum in List
my_list = [1, 5, 3, 9, 2]
print(min(my_list))

# 16. Concatenate Two Lists
list1 = [1, 2, 3]
list2 = [4, 5, 6]
print(list1 + list2)

# 17. Dictionary Example
person = {"name": "Alice", "age": 25}
print(person["name"])
print(person["age"])

# 18. Check if Key Exists in Dictionary
person = {"name": "Alice", "age": 25}
print("Key exists" if "name" in person else "Key does not exist")

# 19. Tuple Example
my_tuple = (1, 2, 3)
print(my_tuple[0])

# 20. While Loop Example
i = 1
while i <= 5:
    print(i)
    i += 1

# Additional Basic Python Examples

# 21. Multiply Two Numbers
a = 5
b = 4
print(a * b)

# 22. Divide Two Numbers
a = 10
b = 2
print(a / b)

# 23. Subtract Two Numbers
a = 8
b = 3
print(a - b)

# 24. Check Positive or Negative Number
num = -4
print("Positive" if num > 0 else "Negative" if num < 0 else "Zero")

# 25. Square of a Number
num = 7
print(num ** 2)

# 26. Print a Pattern (Right Angle Triangle)
for i in range(1, 6):
    print("*" * i)

# 27. Convert Celsius to Fahrenheit
celsius = 25
print((celsius * 9/5) + 32)

# 28. Convert Fahrenheit to Celsius
fahrenheit = 77
print((fahrenheit - 32) * 5/9)

# 29. Check if a String is Palindrome
s = "madam"
print("Palindrome" if s == s[::-1] else "Not Palindrome")

# 30. Swap Two Variables
a = 10
b = 20
a, b = b, a
print("a:", a, "b:", b)

# 31. Find the GCD (Greatest Common Divisor) of Two Numbers
import math
a = 12
b = 15
print(math.gcd(a, b))

# 32. Create a Set and Add Elements
my_set = {1, 2, 3}
my_set.add(4)
print(my_set)

# 33. Remove an Element from a Set
my_set = {1, 2, 3, 4}
my_set.remove(3)
print(my_set)

# 34. Create a Simple Function
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")

# 35. Return the Maximum Value from a List Using a Function
def find_max(lst):
    return max(lst)

my_list = [1, 2, 3, 9, 5]
print(find_max(my_list))

# 36. Generate a Random Number
import random
print(random.randint(1, 100))

# 37. String Formatting
name = "Alice"
age = 25
print(f"My name is {name} and I am {age} years old.")

# 38. Convert String to Integer
s = "123"
print(int(s))

# 39. Convert Integer to String
num = 456
print(str(num))

# 40. Check if a Number is Divisible by 3 and 5
num = 15
print("Divisible by 3 and 5" if num % 3 == 0 and num % 5 == 0 else "Not Divisible by 3 and 5")
