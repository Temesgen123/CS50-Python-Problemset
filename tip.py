# This program calculates tip

def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would ypou like to tip? "))
    tip = dollars*percent
    print(f"Leave ${tip:.2f}")

# Dollar to float function
def dollars_to_float(d):
    return float(d.replace("$", ""))

# Percent tofloat function
def percent_to_float(p):
    return float(p.replace("%", ""))/100

main()


