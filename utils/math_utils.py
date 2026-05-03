import numpy as np

def calculate_angle(a, b, c):
    """
    Calculates the angle at point B (the knee).
    a, b, c are [x, y] coordinates.
    """
    a = np.array(a) # Hip
    b = np.array(b) # Knee
    c = np.array(c) # Ankle

    # Calculate vectors
    radians = np.arctan2(c[1] - b[1], c[0] - b[0]) - np.arctan2(a[1] - b[1], a[0] - b[0])
    angle = np.abs(radians * 180.0 / np.pi)
    
    # Ensure the angle is the interior angle
    if angle > 180.0:
        angle = 360 - angle
        
    return angle