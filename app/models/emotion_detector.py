"""
Reconnaissance d'émotions avec DeepFace.
Charge le modèle en mémoire au démarrage pour éviter latence.
"""
import numpy as np
from deepface import DeepFace
from typing import Dict, Optional
from app.core.config import settings
from app.core.logging import logger
import time

class EmotionDetector:
    def __init__(self):
        """Précharge le modèle DeepFace"""
        logger.info("Loading DeepFace Emotion model...")
        try:
            # Force le chargement du modèle en mémoire
            DeepFace.build_model(model_name=settings.emotion_model_name)
            logger.info("DeepFace Emotion model loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load model: {str(e)}")
            raise
    
    def analyze(self, image: np.ndarray) -> Dict:
        """
        Analyse l'émotion dans l'image.
        
        Args:
            image: numpy array BGR (OpenCV format)
            
        Returns:
            dict avec primary_emotion, confidence, all_emotions, etc.
        """
        start_time = time.time()
        
        try:
            # DeepFace.analyze accepte directement un numpy array
            result = DeepFace.analyze(
                img_path=image,
                actions=['emotion'],
                enforce_detection=False,  # On a déjà vérifié qu'il y a un visage
                detector_backend='skip'    # Skip car on a déjà détecté
            )
            
            inference_time = int((time.time() - start_time) * 1000)
            
            # Si result est une liste (plusieurs visages), prendre le premier
            if isinstance(result, list):
                result = result[0]
            
            emotions = result['emotion']
            primary_emotion = result['dominant_emotion']
            
            # Normaliser les noms d'émotions (DeepFace utilise 'happy' au lieu de 'joy')
            emotion_mapping = {
                'happy': 'joy',
                'sad': 'sad',
                'angry': 'angry',
                'fear': 'fear',
                'surprise': 'surprise',
                'disgust': 'disgust',
                'neutral': 'neutral'
            }
            
            primary_emotion = emotion_mapping.get(primary_emotion, primary_emotion)
            
            # Normaliser tous les scores
            normalized_emotions = {}
            for emotion, score in emotions.items():
                mapped_emotion = emotion_mapping.get(emotion, emotion)
                normalized_emotions[mapped_emotion] = round(score / 100.0, 3)
            
            return {
                "primary_emotion": primary_emotion,
                "confidence": normalized_emotions[primary_emotion],
                "all_emotions": normalized_emotions,
                "inference_time_ms": inference_time
            }
            
        except Exception as e:
            logger.error(f"Error in emotion analysis: {str(e)}")
            raise

# Singleton instance
emotion_detector = EmotionDetector()
