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

# Edge case: conflicting preferences (high energy but chill mood)
paradox_user = {
    "name": "Paradox User",
    "favorite_genre": "ambient",
    "favorite_mood": "chill",
    "target_energy": 0.95
}

# Edge case: user with no exact genre match in dataset
indie_seeker = {
    "name": "Indie Seeker",
    "favorite_genre": "indie rock",
    "favorite_mood": "intense",
    "target_energy": 0.7
}

# Edge case: user who wants very low energy
minimalist = {
    "name": "Minimalist",
    "favorite_genre": "ambient",
    "favorite_mood": "dreamy",
    "target_energy": 0.1
}

# List all profiles for easy iteration during testing
ALL_PROFILES = [gym_rat, study_buddy, country_dreamer]

# Separate list for stress testing (adversarial cases)
STRESS_TEST_PROFILES = [paradox_user, indie_seeker, minimalist]
