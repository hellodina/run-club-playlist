# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

Replace this paragraph with your own summary of what your version does.

---

## How The System Works

My recommender uses **genre, mood, and energy** to match songs to a user's taste.

### Data
- **Songs:** 16 total songs in `data/songs.csv` (10 starter + 6 new)
- **Features per song:** genre, mood, energy, tempo_bpm, valence, danceability, acousticness
- **Genres:** pop, lofi, rock, ambient, jazz, synthwave, indie pop, hip-hop, country, R&B
- **Moods:** happy, chill, intense, moody, relaxed, focused, dreamy, melancholic, uplifting

### User Profile
Each user provides:
- `favorite_genre` (e.g., "pop", "hip-hop", "lofi")
- `favorite_mood` (e.g., "happy", "energetic", "focused")
- `target_energy` (0.0 = mellow, 1.0 = intense)

### Scoring Logic (Algorithm Recipe)
For each song, I calculate a score:
- **+2.0 points** if genre matches user's favorite (strongest signal)
- **+1.0 point** if mood matches user's favorite (moderate signal)
- **0.0 to 1.0 bonus** based on energy proximity (closer to target energy = higher bonus)

**Energy Bonus Formula:** `max(0, 1.0 - |song.energy - user.target_energy|)`
- If user wants energy 0.8 and song has 0.82, bonus = 1.0 - 0.02 = 0.98
- If user wants energy 0.8 and song has 0.3, bonus = 1.0 - 0.5 = 0.5

The system then sorts all songs by score (highest first) and returns the top 5 with explanations.

### Test Personas
I test the recommender with 3 diverse profiles:
1. **Gym Rat** — hip-hop, energetic, energy 0.9
2. **Study Buddy** — lofi, focused, energy 0.3
3. **Country Dreamer** — country, dreamy, energy 0.4

### Known Biases & Limitations
- **Genre dominance:** Genre matches are worth 2.0 points (the most), so mood and energy are secondary
- **Small dataset:** Only 16 songs limits diversity; some genres/moods are underrepresented
- **Exact matching:** The system only rewards exact matches (e.g., "pop" matches "pop", but "indie pop" might not match "pop")
- **Missing features:** The system ignores artist popularity, release date, and cultural context

---

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

Run `python3 -m src.main` to test all 3 profiles. Output:

```
============================================================
Profile: Gym Rat
Taste: hip-hop, energetic, energy 0.9
============================================================

1. Street Cipher (Hard Flow)
   Score: 2.99
   genre match (+2.0) + energy similarity (+0.99)

2. Beat Drop Glory (MC Rise)
   Score: 2.95
   genre match (+2.0) + energy similarity (+0.95)

3. Storm Runner (Voltline)
   Score: 0.99
   energy similarity (+0.99)

4. Gym Hero (Max Pulse)
   Score: 0.97
   energy similarity (+0.97)

5. Sunrise City (Neon Echo)
   Score: 0.92
   energy similarity (+0.92)


============================================================
Profile: Study Buddy
Taste: lofi, focused, energy 0.3
============================================================

1. Focus Flow (LoRoom)
   Score: 3.90
   genre match (+2.0) + mood match (+1.0) + energy similarity (+0.90)

2. Library Rain (Paper Lanterns)
   Score: 2.95
   genre match (+2.0) + energy similarity (+0.95)

3. Midnight Coding (LoRoom)
   Score: 2.88
   genre match (+2.0) + energy similarity (+0.88)

4. Spacewalk Thoughts (Orbit Bloom)
   Score: 0.98
   energy similarity (+0.98)

5. Floating Dreams (Velvet Groove)
   Score: 0.95
   energy similarity (+0.95)


============================================================
Profile: Country Dreamer
Taste: country, dreamy, energy 0.4
============================================================

1. Dusty Roads Home (Country Soul)
   Score: 3.98
   genre match (+2.0) + mood match (+1.0) + energy similarity (+0.98)

2. Sunset Ballad (The Rustlers)
   Score: 2.72
   genre match (+2.0) + energy similarity (+0.72)

3. Floating Dreams (Velvet Groove)
   Score: 1.95
   mood match (+1.0) + energy similarity (+0.95)

4. Focus Flow (LoRoom)
   Score: 1.00
   energy similarity (+1.00)

5. Midnight Coding (LoRoom)
   Score: 0.98
   energy similarity (+0.98)
```

---

## Experiments You Tried

Use this section to document the experiments you ran. For example:

- What happened when you changed the weight on genre from 2.0 to 0.5
- What happened when you added tempo or valence to the score
- How did your system behave for different types of users

---

## Limitations and Risks

Summarize some limitations of your recommender.

Examples:

- It only works on a tiny catalog
- It does not understand lyrics or language
- It might over favor one genre or mood

You will go deeper on this in your model card.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this



