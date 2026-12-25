# Bank Payment Promise For Failing to Say Hello to Customer

greeting = input("Enter greeting. ").lower().strip()

if greeting.startswith("hello"):
    result = "$0"
elif greeting.startswith("h"):
    result = "$20"
else:
    result = "$100"

print(result)
