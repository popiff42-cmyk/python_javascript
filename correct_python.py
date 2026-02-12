# Challenge 1 Write a program in Python that checks if a number is even or odd.
number = int(input("Enter a number:"))
if number % 2 == 0:
    print("Your number is even")
else:
    print("Your number is odd")








# Write a program in Python that checks if a person is eligible to vote based on their age.
age = int(input("Enter age to check voting eligibility:"))
if age < 18:
    print("You are not eligible to vote")
elif age >= 18:
    print("You are eligible to vote")








# Write a program in Python that checks if a number is positive, negative, or zero, and displays the appropriate message.
check_number = int(input("Enter a number to be defined"))
if check_number > 0:
    print("Your number is a positive number!")
elif check_number < 0:
    print("Your number is a negative number!")
else:
    print("Your number is zero!")
























############################################################################################
############################################################################################
############################################################################################
############################################################################################
############################################################################################








# Challenge 2 Write a program in Python that prints numbers from 1 to 10 using a for loop.
for i in range(1, 11):
    print(i)




# Write a program in Python that prints numbers from 1 to 5 using a while loop.
numberprint = 1
while numberprint <= 5:
    print(numberprint)
    numberprint += 1




# Write a program in Python that calculates the factorial of a given number using a loop.
factorial_number = int(input("Enter a number to calculate factorial:"))
factorial = 1
for i in range(1, factorial_number + 1):
    factorial *= i
print("The factorial of " + str(factorial_number) + " is " + str(factorial))












############################################################################################
############################################################################################
############################################################################################
############################################################################################
############################################################################################








# Write a function in Python that greets a user by name.
def greeting():
    name = input("Enter your name:")
    print("Hello " + name + "!!!!")
greeting()








# Write a function in Python that checks if a number is even or odd.
def even_odd_check():
    number = int(input("Enter a number"))
    if number % 2 == 0:
        print("Number is even.")
    else:
        print("Number is odd.")
even_odd_check()








# Write a function in Python that accepts a string and returns the number of vowels in the string
def vowel_count():
    string = input("Enter a string to count how many vowels:")
    vowels = ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]
    count = 0
    for n in string:
        if n in vowels:
            count += 1
    print("The number of vowels in the string is " + str(count))
vowel_count()
















############################################################################################
############################################################################################
############################################################################################
############################################################################################
############################################################################################








# Write a program in python that stores a list of fruits and prints each fruit using a loop.
fruits = ["apple", "banana", "orange", "grape", "kiwi"]
for fruit in fruits:
    print(fruit)




# Write a program in Python that stores student names and their grades in a dictionary, and prints each student's name and grade.
student_grades = {
    "Chandler": 96,
    "Daniel": 87,
    "Christian": 78,
    "Jamey": 53
}
for name, grade in student_grades.items():
    print("Student: " + name + ", Grade: " + str(grade))












# Create an array of numbers in Python and write a function to find the highest number in the array.
import array
def find_highest_number():
    numbers = array.array('i', [10, 25, 3, 47, 5, 68, 7])
    highest = numbers[0]
    for num in numbers:
        if num > highest:
            highest = num
    print("The highest number in the array is " + str(highest))


find_highest_number()