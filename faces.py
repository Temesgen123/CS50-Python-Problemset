# This program converts imoticon to imogi

def main():
     inputString = input("Say just any statement. ")
     convert(inputString)

def convert(value):   
    print(value.replace(":)", "\U0001F642").replace(":(", "\U0001F641"))

main()