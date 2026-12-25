# Maths Interpreter

def main():
    print("This program accepts maths expression and outputs the result.")
    expression = input("Enter Mathematical Expression: ").strip()
    n1, sign, n2 = expression.split()
    if sign == "+":
        result = int(n1) + int(n2)
    elif sign == "-":
        result = int(n1) - int(n2)
    elif sign == "*":
        result = int(n1) * int(n2)
    elif sign == "/":
        if int(n2) != 0:
            result = int(n1) / int(n2)
        else:
            print("Error: Division by zero.") 
            return
    print(f"{result: .1f}")

main()

