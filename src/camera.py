import cv2

class Camera:
    """
    Handles camera capture using OpenCV.
    """
    def __init__(self, source=0):
        self.cap = cv2.VideoCapture(source)
        if not self.cap.isOpened():
            print(f"Error: Could not open video source {source}")

    def get_frame(self):
        """
        Captures a single frame.
        
        Returns:
            numpy.ndarray: The captured frame or None if failed.
        """
        ret, frame = self.cap.read()
        if not ret:
            return None
        return frame

    def release(self):
        """
        Releases the camera resources.
        """
        if self.cap:
            self.cap.release()

if __name__ == "__main__":
    pass
