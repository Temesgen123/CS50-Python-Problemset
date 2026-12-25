# Meal Times Program
def main():
    time_of_the_day = input("Enter time formatted in 24-hours. ").strip()
    time_normalized = convert(time_of_the_day)
    if time_normalized >= 7 and time_normalized <= 8:
        print("Breakfast time")
    elif time_normalized >= 12 and time_normalized <= 13:
        print("Lunch time")
    elif time_normalized >= 18 and time_normalized <= 19:
        print("Dinner time")
    else:
        print("")

def convert(time_of_the_day):
    hour, minute = time_of_the_day.split(":")
    time_normalized = float(hour) + float(minute)/60
    return time_normalized
   
        
if __name__ == "__main__":
    main()