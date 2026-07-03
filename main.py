print("===========================")
print("NUMBER ANALYZER")
print("===========================\n")
def display():
    number= int((input("Enter the Number:\n")))
    print(number)

def even():
    number= int((input("Enter the Number:\n")))
    if number % 2 == 0 :
        print(f"The {number} is Even")
    else:
        print(f"The {number} is not Even")

def odd():
    number= int((input("Enter the Number:\n")))
    if number % 2 != 0 :
        print(f"The {number} is Odd")
    else:
        print(f"The {number} is not Odd")

def total():
    number= input("Enter the Number:\n")
    m_list = [int(num)for num in number]
    total = 0
    for num in m_list:
        total += num
    print("Sum:",total)

def average():
    number= (input("Enter the Number:\n"))
    m_list = [int(num)for num in number]
    total = 0
    for num in m_list:
        total += num
    average = total / len(m_list)
    print("Average:",average)

def large():
    number= (input("Enter the Number:\n"))
    m_list = [int(num)for num in number]
    print("Largest number:",max(m_list))

def small():
    number= (input("Enter the Number:\n"))
    m_list = [int(num)for num in number]
    print("Smallest number:",min(m_list))

def prime():
    number= int((input("Enter the Number:\n")))
    if number <= 1:
        print("Not Prime")
    else:
        for i in range(2, number):
            if number % i == 0:
                print("Not Prime")
                break
        else:
            print("Prime")

def palindrome():
    number= int((input("Enter the Number:\n")))
    original = number
    reverse = 0
    while number > 0:
        digit = number % 10
        reverse = reverse * 10 + digit
        number = number // 10
    if original == reverse:
        print("Palindrome")
    else:
        print("Not Palindrome")

def armstrong():
    number= int((input("Enter the Number:\n")))
    original = number
    digits = len(str(number))
    total = 0
    while number > 0:
        digit = number % 10
        total = total + digit ** digits
        number = number // 10
    if original == total:
        print("Armstrong Number")
    else:
        print("Not an Armstrong Number")


menu = "1. Display numbers\n2. Even numbers\n3. Odd numbers\n4. Sum\n5. Average\n6. Largest digit\n7. Smallest digit\n8. Prime Check\n9. Palindrome Check\n10. Armstrong Check\n11. Exit\n"
while True:
    print(menu)
    choice = int(input("Choose an option:"))

    if choice == 1:
        display()
        
    elif choice == 2:
        even()
        
    elif choice == 3 :
        odd()
        
    elif choice == 4:
        total()
        
    elif choice == 5:
        average()
        
    elif choice == 6:
        large()
        
    elif choice == 7:
        small()

    elif choice == 8:
        prime()
        
    elif choice == 9:
        palindrome()

    elif choice == 10:
        armstrong()
        
    elif choice == 11:
        print("Thank You for using Number Analyser.")
        break
    else:
        print("Invalid input")






