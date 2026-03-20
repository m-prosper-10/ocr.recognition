import pytesseract
import cv2

def extract_text(processed_plate):
    """
    Extracts text from a preprocessed plate image using Tesseract OCR.
    
    Args:
        processed_plate (numpy.ndarray): Binarized plate image.
        
    Returns:
        str: Extracted text.
    """
    if processed_plate is None:
        return ""

    # Configuration:
    # --psm 7: Treat the image as a single text line.
    # --oem 3: Default OCR Engine Mode.
    config = "--psm 7 --oem 3"
    
    text = pytesseract.image_to_string(processed_plate, config=config)
    
    # Strip whitespace and non-alphanumeric characters
    clean_text = "".join(e for e in text if e.isalnum())
    
    return clean_text.upper()

if __name__ == "__main__":
    pass
