
import re


def clean_text(text):
    """
    Clean and normalize extracted resume text.
    """

    # Convert text to lowercase
    text = text.lower()

    # Remove unnecessary special characters.
    # Preserve important technical symbols such as C++, C#, .NET
    text = re.sub(r"[^a-zA-Z0-9\s+#./-]", " ", text)

    # Remove extra spaces and new lines
    text = re.sub(r"\s+", " ", text)

    # Remove spaces at the beginning and end
    text = text.strip()

    return text
