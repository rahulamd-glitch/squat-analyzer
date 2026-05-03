import mediapipe as mp
import cv2

class PoseDetector:
    def __init__(self, model_path='pose_landmarker_lite.task'):
        # Setup the modern Tasks API
        BaseOptions = mp.tasks.BaseOptions
        PoseLandmarker = mp.tasks.vision.PoseLandmarker
        PoseLandmarkerOptions = mp.tasks.vision.PoseLandmarkerOptions
        VisionRunningMode = mp.tasks.vision.RunningMode

        options = PoseLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=model_path),
            running_mode=VisionRunningMode.VIDEO
        )
        self.detector = PoseLandmarker.create_from_options(options)

    def get_landmarks(self, img, frame_timestamp_ms):
        # Convert OpenCV BGR image to MediaPipe RGB Image
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=img)
        
        # Detect landmarks for this specific frame
        result = self.detector.detect_for_video(mp_image, frame_timestamp_ms)
        
        lm_list = []
        if result.pose_landmarks:
            # result.pose_landmarks is a list of poses; we take the first person [0]
            for id, lm in enumerate(result.pose_landmarks[0]):
                h, w, _ = img.shape
                cx, cy = int(lm.x * w), int(lm.y * h)
                lm_list.append([id, cx, cy])
        return lm_list