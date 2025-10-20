"""
Extraction de landmarks faciaux avec MediaPipe Face Mesh.
Utilisé pour l'analyse détaillée et les conseils personnalisés.
"""
import cv2
import numpy as np
import mediapipe as mp
from typing import Optional, Dict, List
from app.core.logging import logger

class LandmarkExtractor:
    # Indices des landmarks clés (sur 468 points MediaPipe)
    LEFT_EYE_INDICES = [33, 160, 158, 133, 153, 144]
    RIGHT_EYE_INDICES = [362, 385, 387, 263, 373, 380]
    MOUTH_INDICES = [61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 291, 308]
    LEFT_EYEBROW_INDICES = [70, 63, 105, 66, 107]
    RIGHT_EYEBROW_INDICES = [336, 296, 334, 293, 300]
    
    def __init__(self):
        """Initialise MediaPipe Face Mesh"""
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            static_image_mode=True,
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5
        )
        logger.info("LandmarkExtractor initialized with MediaPipe Face Mesh")
    
    def extract(self, image: np.ndarray) -> Optional[Dict]:
        """
        Extrait les landmarks faciaux.
        
        Returns:
            dict avec total_points et key_points, ou None si échec
        """
        try:
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            results = self.face_mesh.process(rgb_image)
            
            if not results.multi_face_landmarks:
                return None
            
            landmarks = results.multi_face_landmarks[0]
            h, w, _ = image.shape
            
            # Extraire les points clés
            key_points = {}
            
            # Centre des yeux
            left_eye_pts = [landmarks.landmark[i] for i in self.LEFT_EYE_INDICES]
            right_eye_pts = [landmarks.landmark[i] for i in self.RIGHT_EYE_INDICES]
            
            key_points["left_eye_center"] = [
                int(np.mean([p.x for p in left_eye_pts]) * w),
                int(np.mean([p.y for p in left_eye_pts]) * h)
            ]
            key_points["right_eye_center"] = [
                int(np.mean([p.x for p in right_eye_pts]) * w),
                int(np.mean([p.y for p in right_eye_pts]) * h)
            ]
            
            # Nez (tip)
            nose = landmarks.landmark[1]
            key_points["nose_tip"] = [int(nose.x * w), int(nose.y * h)]
            
            # Bouche (coins et centre)
            mouth_left = landmarks.landmark[61]
            mouth_right = landmarks.landmark[291]
            mouth_top = landmarks.landmark[13]
            mouth_bottom = landmarks.landmark[14]
            
            key_points["mouth_left"] = [int(mouth_left.x * w), int(mouth_left.y * h)]
            key_points["mouth_right"] = [int(mouth_right.x * w), int(mouth_right.y * h)]
            key_points["mouth_center_top"] = [int(mouth_top.x * w), int(mouth_top.y * h)]
            key_points["mouth_center_bottom"] = [int(mouth_bottom.x * w), int(mouth_bottom.y * h)]
            
            return {
                "total_points": 468,
                "key_points": key_points
            }
            
        except Exception as e:
            logger.error(f"Error extracting landmarks: {str(e)}")
            return None
    
    def calculate_feature_metrics(self, landmarks: Dict) -> Dict:
        """
        Calcule des métriques sur les features faciales.
        Utile pour comparaison avec émotion cible.
        
        Returns:
            dict avec mouth_opening, eye_opening, eyebrow_raise
        """
        key_points = landmarks["key_points"]
        
        # 1. Mouth opening (distance vertical bouche)
        mouth_top = key_points["mouth_center_top"]
        mouth_bottom = key_points["mouth_center_bottom"]
        mouth_opening = abs(mouth_bottom[1] - mouth_top[1])
        
        # 2. Eye opening (on pourrait calculer mais simplifié ici)
        # Pour une vraie implémentation, calculer distance verticale paupières
        
        # 3. Mouth width (distance horizontal bouche)
        mouth_left = key_points["mouth_left"]
        mouth_right = key_points["mouth_right"]
        mouth_width = abs(mouth_right[0] - mouth_left[0])
        
        return {
            "mouth_opening": mouth_opening,
            "mouth_width": mouth_width,
            "mouth_aspect_ratio": mouth_width / mouth_opening if mouth_opening > 0 else 0
        }

# Singleton instance
landmark_extractor = LandmarkExtractor()
