"""Variant recommender with different weights for experimentation."""

from typing import Dict, Tuple, List


def score_song_variant(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """Score variant: energy weight doubled, genre weight halved."""
    score = 0.0
    reasons = []

    # Genre match: +1.0 (halved from 2.0)
    if song['genre'] == user_prefs['favorite_genre']:
        score += 1.0
        reasons.append("genre match (+1.0)")

    # Mood match: +1.0 (unchanged)
    if song['mood'] == user_prefs['favorite_mood']:
        score += 1.0
        reasons.append("mood match (+1.0)")

    # Energy similarity: 0.0 to 2.0 bonus (doubled from 1.0)
    energy_distance = abs(song['energy'] - user_prefs['target_energy'])
    energy_bonus = max(0, 2.0 - (2.0 * energy_distance))
    if energy_bonus > 0:
        score += energy_bonus
        reasons.append(f"energy match (+{energy_bonus:.2f})")

    return (score, reasons)


def recommend_songs_variant(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """Variant recommender using altered weights."""
    scored = []
    for song in songs:
        score, reasons = score_song_variant(user_prefs, song)
        explanation = " + ".join(reasons) if reasons else "no matches"
        scored.append((song, score, explanation))

    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[:k]
