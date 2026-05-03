import mediapipe as mp
import os

print(f"Mediapipe Location: {mp.__file__}")
print(f"Current Directory: {os.getcwd()}")

try:
    print(f"Solutions found: {mp.solutions}")
except AttributeError:
    print("Error: 'solutions' not found in this mediapipe module.")