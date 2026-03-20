import cv2
import numpy as np

def detect_plate(image):
    """
    Detects a car number plate and returning the cropped plate image.
    
    Args:
        image (numpy.ndarray): Input image in BGR format.
        
    Returns:
        tuple: (cropped_plate, box_coords) or (None, None) if not found.
    """
    if image is None:
        return None, None

    # 1. Preprocessing
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Noise reduction
    blur = cv2.bilateralFilter(gray, 11, 17, 17)
    
    # Edge detection
    edged = cv2.Canny(blur, 30, 200)

    # 2. Contour detection
    # Find contours and sort them by area (descending)
    cnts, _ = cv2.findContours(edged.copy(), cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    cnts = sorted(cnts, key=cv2.contourArea, reverse=True)[:10]

    plate_cnt = None
    for c in cnts:
        # Approximate the contour
        peri = cv2.arcLength(c, True)
        approx = cv2.approxPolyDP(c, 0.018 * peri, True)

        # If the approximated contour has four points, it's potentially a plate
        if len(approx) == 4:
            # Check aspect ratio to further filter
            x, y, w, h = cv2.boundingRect(approx)
            aspect_ratio = float(w) / h
            
            # Typical number plate aspect ratio is between 2 and 5.5
            if 2.0 <= aspect_ratio <= 5.5:
                plate_cnt = approx
                break

    if plate_cnt is not None:
        x, y, w, h = cv2.boundingRect(plate_cnt)
        cropped_plate = image[y:y+h, x:x+w]
        return cropped_plate, (x, y, w, h)

    return None, None

if __name__ == "__main__":
    # Test with a dummy image or a file if needed
    pass
