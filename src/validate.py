import re

def validate_plate(text):
    """
    Validates the extracted text against plate format patterns.
    
    Args:
        text (str): Extracted text.
        
    Returns:
        str: Validated text or empty string if invalid.
    """
    if not text:
        return ""

    # Basic alphanumeric filter (already done in ocr.py, but good to double check)
    text = re.sub(r'[^A-Z0-9]', '', text)

    # Length check (standard plates usually have 5-8 characters)
    if not (4 <= len(text) <= 10):
        return ""

    return text

if __name__ == "__main__":
    pass
