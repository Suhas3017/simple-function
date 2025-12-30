def reverse_string(s: str) -> str:
    """
    Reverses the input string.

    Args:
        s (str): input text

    Returns:
        str: reversed text
    """
    if not isinstance(s, str):
        raise ValueError("Input must be a string")
    return s[::-1]
