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

## Running the Recommender

**Basic version (original output):**
```bash
python3 -m src.main
```

**Table version (formatted output, optional extension):**
```bash
python3 -m src.main_with_table
```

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

**Weight Shift Experiment:** Halved genre weight (2.0→1.0), doubled energy weight (1.0→2.0).

Result: Top 3 recommendations stayed same for both Gym Rat and Study Buddy. Scores shifted but ranking preserved. Genre signal so strong that halving it doesn't flip order.

**Stress Testing:** Tested 3 edge case profiles:
- Paradox User (wants ambient + chill but energy 0.95): Got genre match but poor energy fit. Contradiction not caught.
- Indie Seeker (wants indie rock, missing from dataset): Zero genre match. Score ~1/3 of matched users.
- Minimalist (wants very low energy 0.1): Works well. System handles low energy fine.

**Finding:** Genre dominance is real. Missing genre kills recommendations. Energy bonus insufficient to compensate.

---

## Limitations and Risks

**Genre matching too strict.** Exact match only. "Indie rock" gets no match bonus from "indie pop". Missing one genre cripples recommendations.

**Small dataset.** 16 songs limits discovery. Some genres sparse. Top 5 could all be same artist.

**Contradictions not caught.** User can request "chill" mood + 0.95 energy (contradictory). System ranks anyway.

**No context.** System ignores lyrics, trends, artist, release date, popularity. Only sees 3 attributes.

**Energy bonus weak.** Genre +2.0 points dominates energy 0-1.0 bonus. Energy only matters when genres tied.

**Exact mood matching.** "Energetic" ≠ "intense" even if semantically similar.

See model_card.md for full analysis.

---

## Reflection

**How recommenders turn data into predictions:** It's math. User preferences + song attributes = weighted scores. No learning, no magic. Genre gets +2.0, mood gets +1.0, energy gets 0-1.0. That's the whole system. Every recommendation has a score and a reason. Most "AI" is just this: take inputs, apply formula, return ranked output.

**Where bias hides:** Design decisions early on (what gets weighted, how much) determine everything downstream. I gave genre 2x mood's weight. That means genre-matched users get ~2.5x the score of mood-matched users. If my dataset skews pop, pop users win. If a user wants missing genre, they lose. Real systems compound this over millions of songs. Small decisions scale into massive inequalities. Missing genres aren't edge cases—they're features of the dataset, and they disappear users.

See [model_card.md](model_card.md) for full analysis.



