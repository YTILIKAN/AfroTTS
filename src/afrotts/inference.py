"""Inférence TTS — local et API REST."""

from pathlib import Path


def synthesize(text: str, model_path: str, output_path: str) -> Path:
    """Génère un fichier audio à partir d'un texte."""
    raise NotImplementedError("À implémenter")
