# Felipe's Taqueria

def main():
    menu_items = {
            "Baja taco": 4.25,
            "Burrito": 7.50,
            "Bowl": 8.50,
            "Nachos": 11.00,
            "Quesadilla": 8.50,
            "Super Burrito": 8.50,
            "Super Quesadilla": 9.50,
            "Taco": 3.00,
            "Tortilla Salad": 8.00 
        }
    total = 0.0
    try:
        while True:
            selected_item = input("Item: ").strip().title()
            if selected_item in menu_items:
                price = menu_items[selected_item]
                total += price
                print(f"Total: ${total:.2f}")
    except KeyboardInterrupt:
        pass
if __name__ == "__main__":
    main()




            
        

        
    