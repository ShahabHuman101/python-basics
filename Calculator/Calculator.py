def main():
    BO= True
    while BO:
        print("Result: ", Calculator())
        if input("Do you want to perform another calculation? (yes/no): ").lower() != "yes":
            BO = False
        
        


def Calculator():
    print("Welcome to the calculator!")
    print("Please select an operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter your choice (1/2/3/4): ")
    print("Enter two numbers:")
    
    num1 = float(input("First number: "))
    num2 = float(input("Second number: "))
    if choice == "1":
        return round(add(num1,num2),2)
    elif choice == "2":
        return round(subtract(num1,num2),2)
    elif choice == "3":
        return round(multiply(num1,num2),2)
    elif choice == "4":
        return round(divide(num1,num2),2)
def add(x, y):
    return x + y
def subtract(x, y):
    return x - y
def multiply(x, y):
    return x *y
def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    else:
        return x / y

main()