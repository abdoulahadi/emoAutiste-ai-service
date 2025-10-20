"""
Détection de visages dans les images.
Utilise MediaPipe Face Detection pour la rapidité.
"""
import cv2
import numpy as np
import mediapipe as mp
from typing import Optional, Tuple, List
from app.core.logging import logger

class FaceDetector:
    def __init__(self):
        """Initialise le détecteur MediaPipe"""
        self.mp_face_detection = mp.solutions.face_detection
        self.detector = self.mp_face_detection.FaceDetection(
            model_selection=1,  # 1 = full range detector
            min_detection_confidence=0.5
        )
        logger.info("FaceDetector initialized with MediaPipe")
    
    def detect(self, image: np.ndarray) -> Tuple[bool, Optional[dict], Optional[str]]:
        """
        Détecte un visage dans l'image.
        
        Returns:
            - face_detected: bool
            - face_bbox: dict avec {x, y, width, height} ou None
            - reason: str expliquant pourquoi pas de détection ou None
        """
        try:
            # Convert BGR to RGB (MediaPipe utilise RGB)
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            results = self.detector.process(rgb_image)
            
            if not results.detections:
                return False, None, "NO_FACE_DETECTED"
            
            if len(results.detections) > 1:
                logger.warning(f"Multiple faces detected: {len(results.detections)}")
                return False, None, "MULTIPLE_FACES_DETECTED"
            
            # Extraire bbox du premier (et seul) visage
            detection = results.detections[0]
            bbox = detection.location_data.relative_bounding_box
            
            h, w, _ = image.shape
            face_bbox = {
                "x": int(bbox.xmin * w),
                "y": int(bbox.ymin * h),
                "width": int(bbox.width * w),
                "height": int(bbox.height * h)
            }
            
            return True, face_bbox, None
            
        except Exception as e:
            logger.error(f"Error in face detection: {str(e)}")
            return False, None, f"DETECTION_ERROR: {str(e)}"
    
    def assess_face_quality(self, image: np.ndarray, face_bbox: dict) -> dict:
        """
        Évalue la qualité du visage détecté.
        
        Returns:
            dict avec brightness, sharpness, frontal_alignment
        """
        # Extract face region
        x, y, w, h = face_bbox["x"], face_bbox["y"], face_bbox["width"], face_bbox["height"]
        face_region = image[y:y+h, x:x+w]
        
        # 1. Brightness (moyenne intensité)
        gray = cv2.cvtColor(face_region, cv2.COLOR_BGR2GRAY)
        brightness = np.mean(gray) / 255.0
        
        # 2. Sharpness (variance du Laplacian)
        laplacian = cv2.Laplacian(gray, cv2.CV_64F)
        sharpness = min(laplacian.var() / 1000.0, 1.0)  # Normaliser
        
        # 3. Frontal alignment (ratio largeur/hauteur proche de 0.75)
        aspect_ratio = w / h if h > 0 else 0
        frontal_alignment = 1.0 - abs(0.75 - aspect_ratio)
        
        return {
            "brightness": round(brightness, 2),
            "sharpness": round(sharpness, 2),
            "frontal_alignment": round(max(0, frontal_alignment), 2)
        }

# Singleton instance
face_detector = FaceDetector()
