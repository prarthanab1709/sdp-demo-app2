def is_palindrome(text: str) -> bool:
    """Return whether text reads the same forwards and backwards."""
    normalized = "".join(character.lower() for character in text if character.isalnum())
    return normalized == normalized[::-1]


def palindrome(text: str) -> bool:
    """Alias for is_palindrome."""
    return is_palindrome(text)


if __name__ == "__main__":
    value = input("Enter text: ")
    print("Palindrome" if is_palindrome(value) else "Not a palindrome")