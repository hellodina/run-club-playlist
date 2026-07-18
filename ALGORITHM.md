# Music Recommender Algorithm

## Flow

Load CSV → Get user taste → Score each song → Sort → Return top 5

```
Load songs.csv (16 songs)
Get user profile (genre, mood, energy target)
FOR each song:
  Genre match? +2.0 points
  Mood match? +1.0 point
  Energy close? +0.0 to 1.0 bonus
SORT by score (highest first)
Return top 5
```

## Scoring Example 1: Strong Match

User wants: pop, happy, energy 0.8  
Song: "Sunrise City" (pop, happy, 0.82)

Score:
- Genre: pop == pop → +2.0
- Mood: happy == happy → +1.0
- Energy: 1.0 - |0.82 - 0.8| = 0.98 → +0.98

**Total: 3.98** Reasons: genre match, mood match, energy match

## Scoring Example 2: Weak Match

Song: "Midnight Coding" (lofi, chill, 0.42)

Score:
- Genre: lofi ≠ pop → 0
- Mood: chill ≠ happy → 0
- Energy: 1.0 - |0.42 - 0.8| = 0.62 → +0.62

**Total: 0.62** Reason: energy similarity only

## Key Points

- Genre/mood: exact match only (binary)
- Energy: continuous bonus based on distance
- High match beats low match
- Reasons show why song ranked
