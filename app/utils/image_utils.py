"""
Utilitaires pour le traitement d'images
"""
import base64
import io
import cv2
import numpy as np
from PIL import Image
from typing import Tuple, Optional
from app.core.logging import logger
from app.core.config import settings

def base64_to_image(base64_string: str) -> Optional[np.ndarray]:
    """
    Convertit une chaîne base64 en image OpenCV (numpy array).
    
    Args:
        base64_string: Image encodée en base64
        
    Returns:
        numpy array BGR ou None si erreur
    """
    try:
        # Décoder base64
        image_bytes = base64.b64decode(base64_string)
        
        # Vérifier la taille
        size_mb = len(image_bytes) / (1024 * 1024)
        if size_mb > settings.max_image_size_mb:
            logger.warning(f"Image too large: {size_mb:.2f}MB")
            return None
        
        # Convertir en PIL Image
        pil_image = Image.open(io.BytesIO(image_bytes))
        
        # Convertir en numpy array RGB
        rgb_array = np.array(pil_image)
        
        # Convertir RGB en BGR (format OpenCV)
        if len(rgb_array.shape) == 2:  # Grayscale
            bgr_array = cv2.cvtColor(rgb_array, cv2.COLOR_GRAY2BGR)
        elif rgb_array.shape[2] == 4:  # RGBA
            bgr_array = cv2.cvtColor(rgb_array, cv2.COLOR_RGBA2BGR)
        else:  # RGB
            bgr_array = cv2.cvtColor(rgb_array, cv2.COLOR_RGB2BGR)
        
        return bgr_array
        
    except Exception as e:
        logger.error(f"Error converting base64 to image: {str(e)}")
        return None

def resize_image(image: np.ndarray, target_size: int = None) -> np.ndarray:
    """
    Redimensionne l'image en gardant le ratio d'aspect.
    
    Args:
        image: Image OpenCV (numpy array)
        target_size: Taille cible pour le plus grand côté
        
    Returns:
        Image redimensionnée
    """
    if target_size is None:
        target_size = settings.target_image_size
    
    h, w = image.shape[:2]
    
    # Si déjà assez petite, ne rien faire
    if max(h, w) <= target_size:
        return image
    
    # Calculer le ratio
    if h > w:
        new_h = target_size
        new_w = int(w * (target_size / h))
    else:
        new_w = target_size
        new_h = int(h * (target_size / w))
    
    resized = cv2.resize(image, (new_w, new_h), interpolation=cv2.INTER_AREA)
    return resized

def image_to_base64(image: np.ndarray, format: str = "JPEG") -> str:
    """
    Convertit une image OpenCV en base64.
    
    Args:
        image: Image OpenCV (numpy array BGR)
        format: Format de sortie (JPEG ou PNG)
        
    Returns:
        Chaîne base64
    """
    try:
        # Convertir BGR en RGB
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Convertir en PIL Image
        pil_image = Image.fromarray(rgb_image)
        
        # Sauvegarder en mémoire
        buffer = io.BytesIO()
        pil_image.save(buffer, format=format)
        buffer.seek(0)
        
        # Encoder en base64
        base64_string = base64.b64encode(buffer.read()).decode('utf-8')
        
        return base64_string
        
    except Exception as e:
        logger.error(f"Error converting image to base64: {str(e)}")
        return ""

def validate_image_format(image_bytes: bytes) -> bool:
    """
    Valide que les bytes correspondent à un format d'image supporté.
    
    Args:
        image_bytes: Bytes de l'image
        
    Returns:
        True si format valide, False sinon
    """
    try:
        pil_image = Image.open(io.BytesIO(image_bytes))
        format = pil_image.format.lower()
        
        return format in settings.supported_formats
        
    except Exception:
        return False
