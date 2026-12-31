def add(n1, n2):
    return n1 + n2

def sub(n1, n2):
    return n1 - n2

def mul(n1, n2):
    return n1 * n2

def div(n1, n2):
    return n1 / n2

print("Please select operation -\n"
      "1. Add\n"
      "1. Subtract\n"
      "1. Multiply\n"
      "1. Divide\n")

sel = int(input("select operation(1-4): "))

n1 = int(input("Enter first number: "))
n2 = int(input("Enter Second number: "))    
    
if sel == 1:
    print(n1, "+", n2, "=", add(n1, n2))
if sel == 2:
    print(n1, "-", n2, "=", sub(n1, n2))
if sel == 3:
    print(n1, "*", n2, "=", mul(n1, n2))
if sel == 4:
    print(n1, "/", n2, "=", div(n1, n2))
if sel == 5:
    print(" Invalid input")