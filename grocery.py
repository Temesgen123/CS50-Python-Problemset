# Grocery List
def main():
    items = []
    try:
        print("Enter grocery item. ")
        while True:
            grocery_item = input().strip()
            if grocery_item:
                  items.append(grocery_item)            
    except KeyboardInterrupt:
            items.sort()
            counts = {}
            for item in items:
                if item in counts:
                    counts[item] += 1
                else:
                     counts[item] = 1
            print("\nSorted Items: ")
            for item, count in counts.items():
                 print(f"{count} {item.upper()}")            
if __name__ == "__main__":
        main()
