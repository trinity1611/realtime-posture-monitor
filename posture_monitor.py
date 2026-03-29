import cv2
import mediapipe as mp
import numpy as np
import time
import winsound
import sys

# Initialize MediaPipe Pose
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)
mp_drawing = mp.solutions.drawing_utils

# Variables
baseline_distance = None  # To store the calibrated "good posture" distance
slouch_start_time = None  # To track how long the user has been slouching
DEBOUNCE_TIME = 3.0       # Seconds of continuous slouching before alerting

print("Starting Posture Monitor...")
print("Instructions:")
print("- Sit up straight and press 'c' to calibrate your good posture.")
print("- If you slouch continuously for >3 seconds, it will beep.")
print("- Press 'q' to quit the application.")

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Could not open webcam.")
    sys.exit(1)

while cap.isOpened():
    success, image = cap.read()
    if not success:
        print("Ignoring empty camera frame.")
        continue

    # To improve performance, optionally mark the image as not writeable to pass by reference.
    image.flags.writeable = False
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = pose.process(image)

    # Draw the pose annotation on the image.
    image.flags.writeable = True
    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
    
    status_text = "Status: Detecting..."
    status_color = (0, 255, 255) # Yellow

    current_distance = None

    if results.pose_landmarks:
        mp_drawing.draw_landmarks(
            image,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS)
            
        landmarks = results.pose_landmarks.landmark
        
        # Get coordinates for Nose(0), Left Shoulder(11), Right Shoulder(12)
        # Coordinates in MediaPipe are normalized [0.0, 1.0], so we multiply by image height for pixel values
        h, w, c = image.shape
        
        nose_y = landmarks[mp_pose.PoseLandmark.NOSE.value].y * h
        left_shoulder_y = landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].y * h
        right_shoulder_y = landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].y * h
        
        # Midpoint of shoulders on Y-axis
        mid_shoulder_y = (left_shoulder_y + right_shoulder_y) / 2.0
        
        # Calculate Vertical Distance
        # We assume nose_y < mid_shoulder_y (nose is above shoulders), so vertical distance is mid_shoulder_y - nose_y
        current_distance = mid_shoulder_y - nose_y
        
        if baseline_distance is None:
            status_text = "Press 'c' to calibrate"
            status_color = (0, 255, 255) # Yellow
        else:
            # Slouch Detection Logic
            # If current distance drops below 85% of baseline, user is leaning forward/down (slouching)
            threshold = 0.85 * baseline_distance
            if current_distance < threshold:
                status_text = "SLOUCHING DETECTED"
                status_color = (0, 0, 255) # Red
                
                # Start or update slouch timer
                if slouch_start_time is None:
                    slouch_start_time = time.time()
                else:
                    elapsed = time.time() - slouch_start_time
                    if elapsed > DEBOUNCE_TIME:
                        # Play a system beep (Frequency: 1000Hz, Duration: 500ms)
                        winsound.Beep(1000, 500)
                        # Reset timer slightly so it doesn't spam infinitely and immediately
                        slouch_start_time = time.time() - (DEBOUNCE_TIME - 1.0) # Beep every 1 sec while slouching
            else:
                status_text = "GOOD POSTURE"
                status_color = (0, 255, 0) # Green
                slouch_start_time = None # Reset timer

    # Display Text
    cv2.putText(image, status_text, (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 
                1, status_color, 2, cv2.LINE_AA)
                
    if baseline_distance is None:
         cv2.putText(image, "Press 'c' to Calibrate", (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 
                0.7, (255, 255, 255), 2, cv2.LINE_AA)
    elif current_distance is not None:
         # Optional: Display current vs baseline distance for debugging
         cv2.putText(image, f"Dist: {current_distance:.1f} / Base: {baseline_distance:.1f}", (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 
                0.6, (255, 255, 255), 1, cv2.LINE_AA)

    cv2.imshow('Posture Monitor', image)
    
    # Keystroke handling
    key = cv2.waitKey(5) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('c'):
        if current_distance is not None:
            baseline_distance = current_distance
            print(f"Calibration successful! Baseline distance: {baseline_distance:.2f}")
            # Give a short beep to confirm calibration
            winsound.Beep(1500, 200)
        else:
            print("Could not calibrate: Make sure you are visible to the camera.")
            winsound.Beep(500, 200)

cap.release()
cv2.destroyAllWindows()
