import cv2
import time
from utils.pose_module import PoseDetector
from utils.math_utils import calculate_angle

def main():
    cap = cv2.VideoCapture(0)
    detector = PoseDetector()
    
    count = 0
    stage = None
    start_time = time.time()

    while cap.isOpened():
        success, img = cap.read()
        if not success: break

        # Calculate timestamp in milliseconds for the AI
        timestamp_ms = int((time.time() - start_time) * 1000)
        
        # Use our updated detector
        lm_list = detector.get_landmarks(img, timestamp_ms)

        if len(lm_list) != 0:
            hip = (lm_list[23][1], lm_list[23][2])
            knee = (lm_list[25][1], lm_list[25][2])
            ankle = (lm_list[27][1], lm_list[27][2])

            angle = calculate_angle(hip, knee, ankle)

            # Squat Logic
            if angle < 90: stage = "down"
            if angle > 160 and stage == "down":
                stage = "up"
                count += 1

            # Manual Drawing (since drawing_utils is also legacy)
            for pt in [hip, knee, ankle]:
                cv2.circle(img, pt, 8, (0, 255, 0), cv2.FILLED)
            cv2.line(img, hip, knee, (255, 255, 255), 3)
            cv2.line(img, knee, ankle, (255, 255, 255), 3)
            cv2.putText(img, str(int(angle)), (knee[0]+15, knee[1]), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

        # Dashboard
        cv2.rectangle(img, (0,0), (250,100), (0,0,0), -1)
        cv2.putText(img, f"REPS: {count}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 3)
        cv2.putText(img, f"STAGE: {stage}", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,0), 2)

        cv2.imshow("Squat Counter 2026", img)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()