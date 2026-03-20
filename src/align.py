import cv2
import numpy as np

def align_plate(plate_image):
    """
    Enhances the plate image for better OCR results.
    
    Args:
        plate_image (numpy.ndarray): Cropped plate image.
        
    Returns:
        numpy.ndarray: Preprocessed and binarized plate image.
    """
    if plate_image is None:
        return None

    # Resize to a consistent height for OCR
    height = 100
    width = int(plate_image.shape[1] * height / plate_image.shape[0])
    resized = cv2.resize(plate_image, (width, height), interpolation=cv2.INTER_CUBIC)

    # Grayscale
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)

    # Thresholding to binarize
    # Using adaptive thresholding for varying lighting conditions
    thresh = cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
        cv2.THRESH_BINARY_INV, 11, 2
    )

    # Optional: Dilation/Erosion to fix broken characters
    kernel = np.ones((2, 2), np.uint8)
    processed = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)

    return processed

if __name__ == "__main__":
    pass
