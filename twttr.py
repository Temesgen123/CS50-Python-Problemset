# Twitter
def main():
    vowels = ["a", "A", "e", "E", "i", "I", "o", "O", "u", "U"]
    vowel_removed_string = ""
    original_string = input("Enter a string. ")
    for char in original_string:
        if char in vowels:
            continue
        else:
            vowel_removed_string += char
    print("Vowel removed: ", vowel_removed_string)

main()
