from collections import Counter

class TemporalFilter:
    """
    Maintains a rolling window of detections to improve accuracy over time.
    """
    def __init__(self, window_size=5):
        self.window_size = window_size
        self.history = []

    def update(self, detection):
        """
        Adds a new detection to the history and returns the most frequent result.
        
        Args:
            detection (str): The current detected plate text.
            
        Returns:
            str: The consensus plate text.
        """
        if not detection:
            return ""

        self.history.append(detection)
        if len(self.history) > self.window_size:
            self.history.pop(0)

        # Count frequencies
        counts = Counter(self.history)
        # Return the most common detection in the window
        most_common = counts.most_common(1)[0][0]
        
        return most_common

if __name__ == "__main__":
    pass
