"""
Exceptions personnalisées de l'application
"""

class FaceNotDetectedError(Exception):
    """Exception levée quand aucun visage n'est détecté"""
    pass

class MultipleFacesError(Exception):
    """Exception levée quand plusieurs visages sont détectés"""
    pass

class ImageProcessingError(Exception):
    """Exception levée lors d'une erreur de traitement d'image"""
    pass

class ModelInferenceError(Exception):
    """Exception levée lors d'une erreur d'inférence du modèle"""
    pass

class InvalidImageFormatError(Exception):
    """Exception levée pour un format d'image invalide"""
    pass
