"""
Service de prétraitement des images
"""
import cv2
import numpy as np
from typing import Optional, Tuple
from app.core.logging import logger
from app.core.config import settings
from app.utils.image_utils import resize_image

class ImageProcessor:
    
    def preprocess(self, image: np.ndarray) -> Tuple[np.ndarray, dict]:
        """
        Prétraite l'image pour l'analyse.
        
        Args:
            image: Image OpenCV (numpy array BGR)
            
        Returns:
            - image traitée
            - dict avec métadonnées (original_size, processed_size, etc.)
        """
        metadata = {}
        
        # Taille originale
        original_h, original_w = image.shape[:2]
        metadata["original_size"] = {"width": original_w, "height": original_h}
        
        # Redimensionner si trop grande
        processed_image = resize_image(image, settings.target_image_size)
        
        # Nouvelle taille
        new_h, new_w = processed_image.shape[:2]
        metadata["processed_size"] = {"width": new_w, "height": new_h}
        
        # Amélioration optionnelle de la qualité
        processed_image = self._enhance_quality(processed_image)
        metadata["enhanced"] = True
        
        return processed_image, metadata
    
    def _enhance_quality(self, image: np.ndarray) -> np.ndarray:
        """
        Améliore la qualité de l'image.
        
        - Égalisation d'histogramme pour améliorer contraste
        - Réduction du bruit
        """
        # Convertir en LAB pour égalisation
        lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        
        # Égaliser le canal L (luminosité)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        l = clahe.apply(l)
        
        # Recombiner
        enhanced_lab = cv2.merge([l, a, b])
        enhanced_bgr = cv2.cvtColor(enhanced_lab, cv2.COLOR_LAB2BGR)
        
        # Légère réduction de bruit
        denoised = cv2.fastNlMeansDenoisingColored(enhanced_bgr, None, 10, 10, 7, 21)
        
        return denoised
    
    def crop_face(self, image: np.ndarray, face_bbox: dict, margin: float = 0.2) -> np.ndarray:
        """
        Découpe le visage avec une marge.
        
        Args:
            image: Image complète
            face_bbox: Bounding box du visage {x, y, width, height}
            margin: Marge en % à ajouter autour du visage
            
        Returns:
            Image du visage découpé
        """
        x, y, w, h = face_bbox["x"], face_bbox["y"], face_bbox["width"], face_bbox["height"]
        
        # Calculer la marge
        margin_w = int(w * margin)
        margin_h = int(h * margin)
        
        # Nouvelles coordonnées avec marge
        x1 = max(0, x - margin_w)
        y1 = max(0, y - margin_h)
        x2 = min(image.shape[1], x + w + margin_w)
        y2 = min(image.shape[0], y + h + margin_h)
        
        # Découper
        face_crop = image[y1:y2, x1:x2]
        
        return face_crop

# Singleton instance
image_processor = ImageProcessor()
