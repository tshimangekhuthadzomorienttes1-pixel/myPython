#This is my first program
print("Hello, Voltage")
print("Welcome to python")

def main(hours, wages):
    person = hours * wages
    return person
    
try:
    num1 = int(input("Enter num1: "))
    num2 = int(input("Enter num2: "))

    results = main(num1,num2)

    print(f"Person cost: {results}")

except ValueError:
    print("Invalid input. Please enter numeric values only.")   
except TypeError as e:
    print(e)
