"""
Test user profiles for the Music Recommender Simulation.
Use these to evaluate how your recommender performs across diverse tastes.
"""

# Persona 1: High-energy hip-hop listener (gym/party)
gym_rat = {
    "name": "Gym Rat",
    "favorite_genre": "hip-hop",
    "favorite_mood": "energetic",
    "target_energy": 0.9
}

# Persona 2: Low-energy lofi listener (study/focus)
study_buddy = {
    "name": "Study Buddy",
    "favorite_genre": "lofi",
    "favorite_mood": "focused",
    "target_energy": 0.3
}

# Persona 3: Dreamy country listener
country_dreamer = {
    "name": "Country Dreamer",
    "favorite_genre": "country",
    "favorite_mood": "dreamy",
    "target_energy": 0.4
}

# List all profiles for easy iteration during testing
ALL_PROFILES = [gym_rat, study_buddy, country_dreamer]
