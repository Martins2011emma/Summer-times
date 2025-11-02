# Get a single character input from the user
character = input("Enter a single character: ")

# Check if the input is exactly one character long
if len(character) == 1:
    # Use the .isalpha() method to check if it's a letter
    if character.isalpha():
        print(f"'{character}' is an alphabet.")
    else:
        print(f"'{character}' is not an alphabet.")
else:
    print("Invalid input. Please enter only one character.")

