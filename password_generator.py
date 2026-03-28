import random
import string


def generate_password(length):
    letters = string.ascii_letters      
    digits = string.digits              
    symbols = string.punctuation        
    all_characters = letters + digits + symbols

    password = "".join(random.choice(all_characters) for _ in range(length))
    return password


def main():
    print("=== Simple Password Generator ===")

    #asking user for  length
    length_input = input("Enter password length: ")

    if not length_input.isdigit():
        print("Please enter a valid number.")
        return

    length = int(length_input)

    if length <= 0:
        print("Length must be greater than 0.")
        return

    # generate and display password
    password = generate_password(length)
    print("Generated Password:", password)


if __name__ == "__main__":
    main()
