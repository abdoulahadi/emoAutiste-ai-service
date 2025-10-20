"""
Calcule la similarité entre l'émotion détectée et l'émotion cible.
Génère un score et des conseils personnalisés.
"""
from typing import Dict, Tuple, List
from app.core.logging import logger

class SimilarityCalculator:
    # Seuils de score selon difficulté
    THRESHOLDS = {
        "easy": {"excellent": 80, "good": 60, "needs_improvement": 40},
        "medium": {"excellent": 85, "good": 70, "needs_improvement": 50},
        "hard": {"excellent": 90, "good": 75, "needs_improvement": 60}
    }
    
    # Conseils par émotion et partie du visage
    TIPS = {
        "joy": {
            "mouth": [
                "Souris un peu plus grand",
                "Montre tes dents",
                "Ouvre davantage ta bouche"
            ],
            "eyes": [
                "Plisse un peu les yeux en souriant",
                "Tes yeux doivent sourire aussi"
            ],
            "eyebrows": [
                "Lève légèrement les sourcils"
            ]
        },
        "sad": {
            "mouth": [
                "Baisse les coins de ta bouche",
                "Ferme un peu ta bouche"
            ],
            "eyes": [
                "Ferme légèrement les yeux",
                "Regarde vers le bas"
            ],
            "eyebrows": [
                "Rapproche tes sourcils",
                "Fronce un peu les sourcils"
            ]
        },
        "angry": {
            "mouth": [
                "Serre les lèvres",
                "Contracte ta mâchoire"
            ],
            "eyes": [
                "Plisse fort les yeux",
                "Fixe droit devant toi"
            ],
            "eyebrows": [
                "Fronce fort les sourcils",
                "Rapproche tes sourcils vers le centre"
            ]
        },
        "fear": {
            "mouth": [
                "Ouvre légèrement la bouche",
                "Laisse ta bouche entrouverte"
            ],
            "eyes": [
                "Ouvre grand les yeux",
                "Écarquille les yeux"
            ],
            "eyebrows": [
                "Lève haut les sourcils",
                "Écarte les sourcils"
            ]
        },
        "surprise": {
            "mouth": [
                "Ouvre grand la bouche",
                "Fais un 'O' avec ta bouche"
            ],
            "eyes": [
                "Ouvre très grand les yeux"
            ],
            "eyebrows": [
                "Lève très haut les sourcils"
            ]
        },
        "disgust": {
            "mouth": [
                "Retrousse ta lèvre supérieure",
                "Plisse le nez"
            ],
            "eyes": [
                "Plisse un peu les yeux"
            ],
            "eyebrows": [
                "Descends un peu les sourcils"
            ]
        },
        "neutral": {
            "mouth": [
                "Garde ta bouche fermée et détendue",
                "Ne souris pas"
            ],
            "eyes": [
                "Regarde droit devant"
            ],
            "eyebrows": [
                "Garde tes sourcils détendus"
            ]
        }
    }
    
    def calculate_match_score(
        self,
        detected_emotion: str,
        detected_confidence: float,
        target_emotion: str,
        difficulty_level: str = "easy"
    ) -> Tuple[int, bool, str, List[str]]:
        """
        Calcule le score de match.
        
        Returns:
            - match_score: int (0-100)
            - is_match: bool
            - feedback_level: str
            - personalized_tips: List[str]
        """
        # Si émotions différentes, score basé sur confidence
        if detected_emotion != target_emotion:
            # Score pénalisé
            base_score = int(detected_confidence * 30)  # Max 30% si mauvaise émotion
            match_score = max(0, min(100, base_score))
            is_match = False
            feedback_level = "try_again"
            tips = self._get_tips_for_target(target_emotion, difficulty_level)
            
        else:
            # Bonne émotion, score basé sur confidence
            base_score = int(detected_confidence * 100)
            match_score = max(0, min(100, base_score))
            
            # Déterminer si c'est un match selon le seuil
            thresholds = self.THRESHOLDS[difficulty_level]
            is_match = match_score >= thresholds["needs_improvement"]
            
            # Niveau de feedback
            if match_score >= thresholds["excellent"]:
                feedback_level = "excellent"
                tips = ["Parfait ! Continue comme ça !"]
            elif match_score >= thresholds["good"]:
                feedback_level = "good"
                tips = self._get_tips_for_target(target_emotion, difficulty_level)[:2]
            elif match_score >= thresholds["needs_improvement"]:
                feedback_level = "needs_improvement"
                tips = self._get_tips_for_target(target_emotion, difficulty_level)
            else:
                feedback_level = "try_again"
                tips = self._get_tips_for_target(target_emotion, difficulty_level)
        
        return match_score, is_match, feedback_level, tips
    
    def calculate_similarity_breakdown(
        self,
        detected_landmarks: Dict,
        target_emotion: str
    ) -> Dict:
        """
        Calcule le breakdown de similarité par partie du visage.
        
        Returns:
            dict avec mouth_shape, eye_opening, eyebrow_position
        """
        # Extraction des métriques des landmarks
        if not detected_landmarks or "key_points" not in detected_landmarks:
            return {
                "mouth_shape": 0.5,
                "eye_opening": 0.5,
                "eyebrow_position": 0.5
            }
        
        key_points = detected_landmarks["key_points"]
        
        # Calculer les métriques (simplifié pour l'exemple)
        mouth_score = self._analyze_mouth(key_points, target_emotion)
        eye_score = self._analyze_eyes(key_points, target_emotion)
        eyebrow_score = self._analyze_eyebrows(key_points, target_emotion)
        
        return {
            "mouth_shape": round(mouth_score, 2),
            "eye_opening": round(eye_score, 2),
            "eyebrow_position": round(eyebrow_score, 2)
        }
    
    def _get_tips_for_target(self, emotion: str, difficulty: str) -> List[str]:
        """Récupère les conseils pour l'émotion cible"""
        emotion_tips = self.TIPS.get(emotion, {})
        
        all_tips = []
        all_tips.extend(emotion_tips.get("mouth", []))
        all_tips.extend(emotion_tips.get("eyes", []))
        all_tips.extend(emotion_tips.get("eyebrows", []))
        
        # Limiter selon difficulté
        if difficulty == "easy":
            return all_tips[:2]
        elif difficulty == "medium":
            return all_tips[:3]
        else:
            return all_tips[:4]
    
    def _analyze_mouth(self, key_points: Dict, target_emotion: str) -> float:
        """Analyse la forme de la bouche"""
        # Calcul simplifié - dans une vraie impl, comparer avec référence
        mouth_top = key_points.get("mouth_center_top", [0, 0])
        mouth_bottom = key_points.get("mouth_center_bottom", [0, 0])
        mouth_left = key_points.get("mouth_left", [0, 0])
        mouth_right = key_points.get("mouth_right", [0, 0])
        
        mouth_height = abs(mouth_bottom[1] - mouth_top[1])
        mouth_width = abs(mouth_right[0] - mouth_left[0])
        
        aspect_ratio = mouth_width / mouth_height if mouth_height > 0 else 1.0
        
        # Scores attendus par émotion (valeurs indicatives)
        expected_ratios = {
            "joy": 4.0,      # Large smile
            "sad": 6.0,      # Narrow mouth
            "angry": 5.0,    # Tight lips
            "fear": 3.0,     # Open mouth
            "surprise": 2.0, # Very open
            "disgust": 5.0,  # Wrinkled
            "neutral": 6.0   # Relaxed
        }
        
        expected = expected_ratios.get(target_emotion, 4.0)
        difference = abs(aspect_ratio - expected)
        score = max(0.0, 1.0 - (difference / expected))
        
        return score
    
    def _analyze_eyes(self, key_points: Dict, target_emotion: str) -> float:
        """Analyse l'ouverture des yeux"""
        # Calcul simplifié
        # Dans une vraie impl, calculer distance verticale paupières
        
        # Scores par défaut selon émotion
        default_scores = {
            "joy": 0.7,      # Eyes slightly closed from smile
            "sad": 0.5,      # Droopy eyes
            "angry": 0.6,    # Narrowed eyes
            "fear": 0.9,     # Wide open
            "surprise": 1.0, # Very wide
            "disgust": 0.6,  # Squinted
            "neutral": 0.7   # Normal
        }
        
        return default_scores.get(target_emotion, 0.7)
    
    def _analyze_eyebrows(self, key_points: Dict, target_emotion: str) -> float:
        """Analyse la position des sourcils"""
        # Calcul simplifié
        # Dans une vraie impl, calculer hauteur sourcils vs yeux
        
        # Scores par défaut selon émotion
        default_scores = {
            "joy": 0.7,      # Slightly raised
            "sad": 0.6,      # Inner corners raised
            "angry": 0.8,    # Lowered and close
            "fear": 0.9,     # Raised high
            "surprise": 1.0, # Very high
            "disgust": 0.6,  # Lowered
            "neutral": 0.7   # Relaxed
        }
        
        return default_scores.get(target_emotion, 0.7)
    
    def calculate_difficulty_adjustment(
        self,
        current_level: str,
        match_score: int,
        attempt_number: int
    ) -> Dict:
        """
        Suggère un ajustement de difficulté.
        
        Returns:
            dict avec current_level, recommended_next, reason
        """
        levels = ["easy", "medium", "hard"]
        current_index = levels.index(current_level)
        
        # Si plusieurs succès consécutifs, augmenter difficulté
        if match_score >= 90 and attempt_number >= 3:
            if current_index < len(levels) - 1:
                return {
                    "current_level": current_level,
                    "recommended_next": levels[current_index + 1],
                    "reason": "Tu réussis très bien ! Essayons un niveau plus difficile."
                }
        
        # Si plusieurs échecs, baisser difficulté
        if match_score < 50 and attempt_number >= 5:
            if current_index > 0:
                return {
                    "current_level": current_level,
                    "recommended_next": levels[current_index - 1],
                    "reason": "Essayons un niveau plus facile pour mieux apprendre."
                }
        
        # Sinon garder le même niveau
        return {
            "current_level": current_level,
            "recommended_next": current_level,
            "reason": "Continue à ce niveau, tu progresses bien !"
        }

# Singleton instance
similarity_calculator = SimilarityCalculator()
