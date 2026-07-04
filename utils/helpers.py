def clean_text(text: str) -> str:
    """Simple function to strip HTML or extra whitespace."""
    if not text:
        return ""
    # Very basic cleaning; in a real app, you might use regex here
    return text.strip().replace("\n", " ")

def validate_email(email: str) -> bool:
    """Conditional logic to check for basic email validity."""
    if "@" in email and "." in email:
        return True
    return False