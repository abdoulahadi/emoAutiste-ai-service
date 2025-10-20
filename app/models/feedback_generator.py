"""
Génération de feedback pédagogique adapté aux enfants TSA
"""
from typing import Dict, List
from app.core.logging import logger

class FeedbackGenerator:
    
    # Messages de feedback par niveau et émotion
    FEEDBACK_MESSAGES = {
        "excellent": {
            "joy": "Super ! Tu as fait un très beau sourire ! 🌟",
            "sad": "Parfait ! Tu montres bien la tristesse ! 👏",
            "angry": "Excellent ! Tu fais bien le visage en colère ! 💪",
            "fear": "Bravo ! Tu montres bien la peur ! ⭐",
            "surprise": "Génial ! Tu es très surpris ! 🎉",
            "disgust": "Très bien ! Tu montres bien le dégoût ! ✨",
            "neutral": "Parfait ! Ton visage est bien neutre ! 👍"
        },
        "good": {
            "joy": "Bien ! Continue de sourire comme ça ! 😊",
            "sad": "C'est bien ! Tu peux être encore plus triste ! 🙂",
            "angry": "Pas mal ! Essaie d'être un peu plus en colère ! 💪",
            "fear": "Bien ! Montre encore plus de peur ! 👍",
            "surprise": "Bien ! Sois encore plus surpris ! ⭐",
            "disgust": "Pas mal ! Tu peux faire encore mieux ! 🙂",
            "neutral": "Bien ! Reste neutre ! 👍"
        },
        "needs_improvement": {
            "joy": "Presque ! Essaie de sourire plus grand ! 🌈",
            "sad": "On y est presque ! Fais un visage plus triste ! 💙",
            "angry": "Continue ! Fronce plus les sourcils ! 🔥",
            "fear": "Encore un effort ! Ouvre plus les yeux ! 💙",
            "surprise": "Presque ! Ouvre encore plus la bouche ! 🌟",
            "disgust": "Continue ! Plisse un peu plus le nez ! 💙",
            "neutral": "Presque ! Détends ton visage ! 🙂"
        },
        "try_again": {
            "joy": "On réessaie ? Regarde l'exemple de la joie ! 🎯",
            "sad": "Regarde bien l'exemple de tristesse et réessaie ! 🎯",
            "angry": "Observe l'exemple de colère et recommence ! 🎯",
            "fear": "Regarde l'exemple de peur et réessaie ! 🎯",
            "surprise": "Observe bien la surprise et recommence ! 🎯",
            "disgust": "Regarde l'exemple de dégoût et réessaie ! 🎯",
            "neutral": "Observe le visage neutre et recommence ! 🎯"
        }
    }
    
    # Actions suivantes recommandées
    NEXT_ACTIONS = {
        "excellent": "Passe à l'émotion suivante !",
        "good": "Essaie encore une fois pour améliorer !",
        "needs_improvement": "Regarde l'exemple et réessaie !",
        "try_again": "Clique pour voir la démonstration !"
    }
    
    # Indices visuels et audio
    VISUAL_CUES = {
        "excellent": "green_checkmark",
        "good": "yellow_star",
        "needs_improvement": "blue_arrow_up",
        "try_again": "orange_info"
    }
    
    AUDIO_CUES = {
        "excellent": "success_sound.mp3",
        "good": "good_job_sound.mp3",
        "needs_improvement": "encourage_sound.mp3",
        "try_again": "hint_sound.mp3"
    }
    
    def generate(
        self,
        match_score: int,
        target_emotion: str,
        detected_emotion: str,
        attempt_number: int,
        child_age: int,
        similarity_breakdown: Dict,
        specific_tips: List[str]
    ) -> Dict:
        """
        Génère un feedback personnalisé.
        
        Args:
            match_score: Score de correspondance (0-100)
            target_emotion: Émotion cible
            detected_emotion: Émotion détectée
            attempt_number: Numéro de la tentative
            child_age: Âge de l'enfant
            similarity_breakdown: Détails de la similarité
            specific_tips: Conseils spécifiques
            
        Returns:
            dict avec feedback et adaptive_guidance
        """
        # Déterminer le niveau de feedback
        if match_score >= 85:
            level = "excellent"
        elif match_score >= 70:
            level = "good"
        elif match_score >= 50:
            level = "needs_improvement"
        else:
            level = "try_again"
        
        # Message principal
        primary_message = self.FEEDBACK_MESSAGES[level].get(
            target_emotion,
            "Continue, tu peux le faire !"
        )
        
        # Conseils adaptés à l'âge
        adapted_tips = self._adapt_tips_to_age(specific_tips, child_age)
        
        # Guidance adaptative basée sur les tentatives
        adaptive_guidance = self._calculate_adaptive_guidance(
            attempt_number, 
            match_score, 
            child_age
        )
        
        return {
            "feedback": {
                "level": level,
                "primary_message": primary_message,
                "specific_tips": adapted_tips,
                "visual_cue": self.VISUAL_CUES[level],
                "audio_cue": self.AUDIO_CUES[level],
                "next_action": self.NEXT_ACTIONS[level]
            },
            "adaptive_guidance": adaptive_guidance
        }
    
    def _adapt_tips_to_age(self, tips: List[str], age: int) -> List[str]:
        """Adapte le langage des conseils selon l'âge"""
        if age <= 7:
            # Simplifier pour les plus jeunes
            return [tip.replace("légèrement", "un peu").replace("davantage", "plus") 
                    for tip in tips[:2]]  # Max 2 conseils
        elif age <= 12:
            return tips[:3]  # Max 3 conseils
        else:
            return tips[:4]  # Max 4 conseils pour adolescents
    
    def _calculate_adaptive_guidance(
        self, 
        attempt_number: int, 
        match_score: int,
        child_age: int
    ) -> Dict:
        """
        Calcule les aides adaptatives à proposer.
        
        Returns:
            dict avec show_demo_video, show_mirror_mode, simplify_instructions
        """
        show_demo_video = False
        show_mirror_mode = False
        simplify_instructions = False
        
        # Proposer vidéo démo après 3 tentatives < 50%
        if attempt_number >= 3 and match_score < 50:
            show_demo_video = True
        
        # Mode miroir pour jeunes enfants si difficulté
        if child_age <= 8 and attempt_number >= 2 and match_score < 60:
            show_mirror_mode = True
        
        # Simplifier instructions après 4 tentatives
        if attempt_number >= 4 and match_score < 70:
            simplify_instructions = True
        
        return {
            "show_demo_video": show_demo_video,
            "show_mirror_mode": show_mirror_mode,
            "simplify_instructions": simplify_instructions
        }

# Singleton instance
feedback_generator = FeedbackGenerator()
