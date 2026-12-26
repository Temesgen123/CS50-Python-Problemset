# Vanity plate

def main():
    plate = input("Enter plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(plate_text):
    validity = True   
    if len(plate_text) < 2 or len(plate_text) > 6:
        validity = False   
    if validity:
        for i in range(2):
            if not plate_text[i].isalpha():
                validity = False
    if validity:
        for i in range(len(plate_text) - 1):  
            if plate_text[i].isdigit() and plate_text[i + 1].isalpha():
                validity = False   
    if validity:         
        for i in range(len(plate_text)):
            if plate_text[i].isdigit() and plate_text[i] == "0":
                validity = False
                return validity 
            if not plate_text[i].isalnum():
                validity = False
                return validity    
            if plate_text[i].isdigit() and plate_text[i] != "0" and plate_text[i-1].isalpha():
                validity = True
                return validity 
               
    return validity
main()

