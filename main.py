from cipher import caesar_cipher
from art import text2art

def main():
    """Main function to run the Caesar Cipher CLI."""
    print(text2art("Caesar Cipher",))
    print("Enter '-caesar' to quit!")
    print("===========================================================================")

    # To handle the exit case
    def end():
        print("Exiting the program.....")
        exit()

    # Get the mode from the user
    while True:
        mode = input("Choose a mode (e/d): ").lower()
        if mode in ['e', 'd']:
            break
        elif mode == "-caesar":
            end()
        else:
            print("Invalid mode. Please enter 'e'=encrypt or 'd'=decrypt.")

    # Get the message from the user
    while True:
        message = input("Enter your message: ")

        if message == "-caesar":
            end()
        elif message:
            break

    # Get the shift key from the user
    while True:
        try:
            key = int(input("Enter the shift key (Integer): "))
            break
        except ValueError:
            print("Invalid key. Please enter a whole number.")
        if message == "-caesar":
            end()

    # Process the message
    result = caesar_cipher(message, key, mode)

    # Print the result
    print(f"\n--- Result {"Decrpyted" if mode=="d" else "Encrypted"} Message---")
    print(result)
    print( "---------------------------------------------------------------------------")

if __name__ == "__main__":
    main()