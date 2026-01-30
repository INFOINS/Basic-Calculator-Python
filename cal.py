def sum(a,b):
    return a+b
    
def sub(a,b):
    return a-b
    
def mul(a,b):
    return a*b  

def div(a,b):
    if b==0:
        return "error"
    return a/b


while True:
    print("\n Smart Calculator")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")
    
    choice = input("choose option {1 to 5}:")
    
    if choice == "5":
        break
    
    num1 = float(input("Enter First Number:" ))
    num2 = float(input("Enter Second Number:"))
    
    if choice == "1":
        print("Result:",sum(num1,num2))
    
    if choice == "2":
        print("Result:",sub(num1,num2))
        
    if choice == "3":
        print("Result:",mul(num1,num2))
        
    if choice == "4":
        print("Result:",div(num1,num2))
