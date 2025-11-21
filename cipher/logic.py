def caesar_cipher(text="", shift=0, mode="enctrpt"):
    """
    Encrypts or decrypts a message using the Caesar cipher.

    Args:
        text (str): The message to process.
        shift (int): The number of positions to shift letters.
        mode (str): 'encrypt' or 'decrypt'.

    Returns:
        str: The processed message.
    """

    if mode == 'd':
        shift = -shift

    result = ""
    for char in text:
        if char.isalpha():
            start = ord('a') if char.islower() else ord('A')
            # Calculate the shifted position
            shifted_pos = (ord(char) - start + shift) % 26
            # Convert back to a character
            result += chr(start + shifted_pos)
        else:
            # Keep non-alphabetic characters as they are
            result += char
    return result
