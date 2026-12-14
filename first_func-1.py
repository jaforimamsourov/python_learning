def try1():
    print("I'm learning function")
    print("Welcome to my function learning day : 01")

try1()

# <-- Task : 01 -- >

"""একটি welcome() নামে Function তৈরি করো।

Function-এর ভিতরে নিচের তিনটি message print করবে:
1. Welcome to Python Programming!
2. I am learning Python Functions.
3. Let's build something amazing!"""

def welcome():
    print("1. Welcome to Python Programming!")
    print("2. I am learning Python Functions.")
    print("3. Let's build something amazing!")
welcome()


# <-- Task: Create a student_info() Function -- > 
# 
def student_info():
    student_name = input("Enter Student Name : ")
    Age = int(input("Enter Student Age : "))
    print(f"Mr. {student_name} is learning Python Proggraming And his/her goal is become a developer. He/she is just {Age} years old.! ")
# 
student_info()
# 
# <-- Task: Create a student_info() Function -- > 
# 
# [
# Student Name: Sowrov
# Age: 22
# Learning: Python Programming
# Goal: Become a Python Developer
# ]
# 
def student_info():
    print("Student Name : Sowrov")
    print("Age : 22")
    print("Learing : Python Programming")
    print("Goal : Become a Python Developer")
student_info()
student_info()

# <-- Task: Create a calculate_square() Function -- >
def calculate_square():
    number = 8
    number *= number
    print(number)
calculate_square()

# < -- Task: Create a calculate_rectangle() Function -- >

def calculate_rectangle(Length, Width):
    Area = Length * Width
    Perimeter = 2 *( Length + Width)

    print(f"Area = {Area} & Perimeter = {Perimeter}")

calculate_rectangle(10,5)


"""< -- Create a calculate_bill() Function

একটি দোকানে তুমি ৩টি Product কিনেছো।
- Product Price = 500
- Quantity = 3
- VAT = 5%
তোমার কাজ:
1. Total Price বের করবে।
2. VAT Amount বের করবে।
3. Final Bill বের করবে।
-- >"""

def calculate_bill(price, quantity):
    Total_price = price * quantity
    vat = Total_price * (5/100)
    Final_bill = Total_price + vat
    print(f"Total price = {Total_price}")
    print(f"Vat '+5%' = {vat}")
    print(f"Your final Bill = {Final_bill} BDT only.")
calculate_bill(500,3)

"""Task: Shopping Discount Calculator
একটি দোকানে একজন customer কিছু Product কিনেছে।
- Product Price = 2000 BDT
- Quantity = 3
- Discount = 10%
তোমার কাজ:
1. Total Price বের করবে।
2. Discount Amount বের করবে।
3. Discount বাদ দিয়ে Final Bill বের করবে।"""

def calculate_discount(price,quantity):
    Total_price = price * quantity
    Discount = Total_price *(10/100)
    Final_bill = Total_price - Discount
    print(f"Your final bill = {Final_bill}, Discount amount = {Discount}")
calculate_discount(int(input("Enter product price : ")), int(input("Enter product quantity : ")))
