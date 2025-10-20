"""
Service d'orchestration de l'analyse émotionnelle complète
"""
import time
from typing import Dict
from app.models.face_detector import face_detector
from app.models.emotion_detector import emotion_detector
from app.models.landmark_extractor import landmark_extractor
from app.services.image_processor import image_processor
from app.services.similarity_calculator import similarity_calculator
from app.core.logging import logger
from app.core.config import settings
import numpy as np

class EmotionAnalysisService:
    
    async def analyze_emotion(
        self,
        image: np.ndarray,
        target_emotion: str,
        include_landmarks: bool = True,
        include_detailed_scores: bool = True
    ) -> Dict:
        """
        Analyse complète d'une image pour la reconnaissance d'émotion.
        
        Args:
            image: Image OpenCV (numpy array BGR)
            target_emotion: Émotion cible à comparer
            include_landmarks: Inclure les landmarks faciaux
            include_detailed_scores: Inclure tous les scores d'émotions
            
        Returns:
            dict avec analyse complète
        """
        start_time = time.time()
        
        try:
            # 1. Prétraitement de l'image
            logger.info("Preprocessing image...")
            processed_image, preprocess_metadata = image_processor.preprocess(image)
            
            # 2. Détection du visage
            logger.info("Detecting face...")
            face_detected, face_bbox, reason = face_detector.detect(processed_image)
            
            if not face_detected:
                return self._build_no_face_response(reason, start_time)
            
            # 3. Évaluation de la qualité du visage
            logger.info("Assessing face quality...")
            face_quality = face_detector.assess_face_quality(processed_image, face_bbox)
            
            # 4. Extraction des landmarks (si demandé)
            facial_landmarks = None
            if include_landmarks:
                logger.info("Extracting facial landmarks...")
                landmarks_data = landmark_extractor.extract(processed_image)
                if landmarks_data:
                    facial_landmarks = landmarks_data
            
            # 5. Découper le visage pour l'analyse d'émotion
            face_crop = image_processor.crop_face(processed_image, face_bbox)
            
            # 6. Reconnaissance d'émotion
            logger.info("Analyzing emotion...")
            emotion_result = emotion_detector.analyze(face_crop)
            
            # 7. Construire la réponse
            inference_time = int((time.time() - start_time) * 1000)
            
            response = {
                "face_detected": True,
                "primary_emotion": emotion_result["primary_emotion"],
                "confidence": emotion_result["confidence"],
                "processing_metadata": {
                    "model_version": "DeepFace-Emotion-v1.0",
                    "inference_time_ms": inference_time,
                    "gpu_used": settings.use_gpu
                }
            }
            
            # Ajouter les détails optionnels
            if include_detailed_scores:
                response["all_emotions"] = emotion_result["all_emotions"]
            
            if facial_landmarks:
                response["facial_landmarks"] = facial_landmarks
            
            response["face_quality"] = face_quality
            
            # Suggestions si qualité faible
            suggestions = self._generate_quality_suggestions(face_quality)
            if suggestions:
                response["suggestions"] = suggestions
            
            return response
            
        except Exception as e:
            logger.error(f"Error in emotion analysis: {str(e)}")
            raise
    
    def _build_no_face_response(self, reason: str, start_time: float) -> Dict:
        """Construit une réponse quand aucun visage n'est détecté"""
        inference_time = int((time.time() - start_time) * 1000)
        
        suggestions = []
        if reason == "NO_FACE_DETECTED":
            suggestions = [
                "Assure-toi que ton visage est bien visible",
                "Rapproche-toi de la caméra",
                "Vérifie l'éclairage de la pièce"
            ]
        elif reason == "MULTIPLE_FACES_DETECTED":
            suggestions = [
                "Un seul visage doit être visible",
                "Demande aux autres de sortir du cadre"
            ]
        else:
            suggestions = [
                "Vérifie ta webcam",
                "Réessaie avec une meilleure qualité d'image"
            ]
        
        return {
            "face_detected": False,
            "primary_emotion": None,
            "confidence": None,
            "all_emotions": None,
            "facial_landmarks": None,
            "face_quality": None,
            "processing_metadata": {
                "model_version": "DeepFace-Emotion-v1.0",
                "inference_time_ms": inference_time,
                "gpu_used": settings.use_gpu
            },
            "reason": reason,
            "suggestions": suggestions
        }
    
    def _generate_quality_suggestions(self, face_quality: Dict) -> list:
        """Génère des suggestions basées sur la qualité du visage"""
        suggestions = []
        
        if face_quality["brightness"] < 0.3:
            suggestions.append("L'image est trop sombre, augmente la luminosité")
        elif face_quality["brightness"] > 0.8:
            suggestions.append("L'image est trop lumineuse, réduis la luminosité")
        
        if face_quality["sharpness"] < 0.3:
            suggestions.append("L'image est floue, reste bien immobile")
        
        if face_quality["frontal_alignment"] < 0.5:
            suggestions.append("Regarde bien la caméra de face")
        
        return suggestions
    
    async def compare_with_target(
        self,
        detected_emotion: str,
        detected_confidence: float,
        detected_landmarks: dict,
        target_emotion: str,
        difficulty_level: str = "easy",
        attempt_number: int = 1
    ) -> Dict:
        """
        Compare l'émotion détectée avec la cible.
        
        Returns:
            dict avec match_score, is_match, feedback, etc.
        """
        try:
            # 1. Calculer le score de match
            match_score, is_match, feedback_level, tips = similarity_calculator.calculate_match_score(
                detected_emotion=detected_emotion,
                detected_confidence=detected_confidence,
                target_emotion=target_emotion,
                difficulty_level=difficulty_level
            )
            
            # 2. Calculer la breakdown de similarité
            similarity_breakdown = similarity_calculator.calculate_similarity_breakdown(
                detected_landmarks=detected_landmarks,
                target_emotion=target_emotion
            )
            
            # 3. Ajustement de difficulté
            difficulty_adjustment = similarity_calculator.calculate_difficulty_adjustment(
                current_level=difficulty_level,
                match_score=match_score,
                attempt_number=attempt_number
            )
            
            return {
                "match_score": match_score,
                "is_match": is_match,
                "similarity_breakdown": similarity_breakdown,
                "feedback_level": feedback_level,
                "personalized_tips": tips,
                "difficulty_adjustment": difficulty_adjustment
            }
            
        except Exception as e:
            logger.error(f"Error in comparison: {str(e)}")
            raise

# Singleton instance
emotion_analysis_service = EmotionAnalysisService()
