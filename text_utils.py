"""Text helpers used as a second DevSLM test-generation target."""


def reverse_text(text):
    """Return the text reversed."""
    return text[::-1]


def count_words(text):
    """Return the number of words in text (0 for blank input)."""
    if not text.strip():
        return 0
    return len(text.split())


def capitalize_words(text):
    """Return the text with each word capitalized."""
    return text.title()
