# Conditional statement excercise

x = int(input("What's x? "))
y = int(input("What's y? "))

if x < y :
    print("x is less than y")
if x > y :
    print("x is greater than y")
if x == y:
    print("x is equal to y")

# OR
if x < y :
    print("x is less than y")
elif x > y :
    print("x is greater than y")
else:
    print("x is equal to y")

if x < y or x > y:
    print("x is not eqaul to y")
else:
    print("x is equalt to y")

# Grading Student Scores
score = int(input("Score:"))
if score >= 90 and score <= 100:
    print("Grade: A")
elif score >= 80 and score < 90:
    print("Grade: B")
elif score >= 70 and score < 80:
    print("Grade: C")
elif score >= 60 and score < 70:
    print("Grade: D")
else:    
    print("Grade: F")

# Check if a number is odd or even
def main():
    x = int(input("What's x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")

def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False
# Note: you can write the above function as 
def is_even(n):
    return True if n % 2 == 0 else False

main()




