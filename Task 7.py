
# DICTIONARIES

# 1. Create a dictionary with 5 students and their marks
students = {"Arun":85,"Bala":92,"Charan":78,"Deepa":88,"Esha":95} 
print("Students Dictionary:", students)

# 2. Access and print the marks of a specific student
print("Marks of Bala:", students["Bala"])

# 3. Add a new student to the dictionary
students["Fathima"] = 90
print("After Adding New Student:", students)

# 4. Find the student with the highest marks
highest_student = max(students, key=students.get)
print("Highest Marks Student:", highest_student)
print("Marks:", students[highest_student])

# 5. Merge two dictionaries into one
dict1 = {"Arun": 85, "Bala": 92}
dict2 = {"Charan": 78, "Deepa": 88}
merged_dict = {**dict1, **dict2}
print("Merged Dictionary:", merged_dict)

# 6. Count character frequencies in a string using a dictionary
text = "hello"
frequency = {}
for char in text:
    frequency[char] = frequency.get(char, 0) + 1
print("Character Frequencies:", frequency)

# FUNCTIONS

# 1. Find the length of a string
def string_length(text):
    return len(text)
print("Length of String:", string_length("Python"))


# 2. Find the maximum value of the number
def find_max(numbers):
    return max(numbers)
print("Maximum Value:", find_max([10, 20, 5, 30, 15]))


# 3. Find the minimum value of the number
def find_min(numbers):
    return min(numbers)
print("Minimum Value:", find_min([10, 20, 5, 30, 15]))


# 4. Find the sum of the number
def find_sum(numbers):
    return sum(numbers)
print("Sum:", find_sum([10, 20, 5, 30, 15]))


# 5. Factorial using recursion function
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)
print("Factorial of 5:", factorial(5))


# 6. Write a function student_details(name, roll, dept)
#    that prints the details using positional arguments
def student_details(name, roll, dept):
    print("Name:", name)
    print("Roll No:", roll)
    print("Department:", dept)
student_details("Arun", 101, "CSE")


# 7. Write a function calculate_total(marks1, marks2, marks3)
#    to calculate the total marks of a student using positional arguments
def calculate_total(marks1, marks2, marks3):
    return marks1 + marks2 + marks3
print("Total Marks:", calculate_total(85, 90, 88))


# 8. Write a function rectangle_area(length, width)
#    that calculates the area of a rectangle using positional argument
def rectangle_area(length, width):
    return length * width
print("Area of Rectangle:", rectangle_area(10, 5))

# 9. Write a function greet_user(name, message='Good Morning')
#    that prints a greeting using default argument
def greet_user(name, message="Good Morning"):
    print(message, name)
greet_user("Arun")
greet_user("Bala", "Welcome")


# 10. Write a function add_numbers(*args)
#     that returns the sum of any number of values
def add_numbers(*args):
    return sum(args)
print("Sum of Numbers:", add_numbers(10, 20, 30, 40))


# 11. Write a function multiply_all(*args)
#     that multiplies any number of values
def multiply_all(*args):
    result = 1
    for num in args:
        result *= num
    return result
print("Product of Numbers:", multiply_all(2, 3, 4, 5))
