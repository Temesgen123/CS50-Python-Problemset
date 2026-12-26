# Coke Machine

def main():
    amount_due = 50
    change_owed = 0
    inserted_amount = 0

    while inserted_amount < 50:
        coin_added = int(input("Insert coin. "))
        if coin_added == 5 or coin_added == 10 or coin_added == 25:
            inserted_amount += coin_added
        amount_due = 50 - inserted_amount
        change_owed = inserted_amount - 50
        if inserted_amount <= 50:
             print(f"Amount Due: {amount_due}") 
        if inserted_amount > 50:
            print(f"Change Owed: {change_owed}")      

main()
