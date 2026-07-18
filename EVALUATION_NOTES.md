# Evaluation Notes

## Profile Analysis

### Gym Rat: Why Street Cipher Ranked First

User wants: hip-hop + energetic + energy 0.9

Street Cipher scores:
- Genre: hip-hop == hip-hop ✓ → +2.0
- Mood: intense == energetic ✗ → 0 (exact match only)
- Energy: 0.89 vs 0.9 → very close → +0.99

Total: 2.99

**Why it works:** Perfect genre match + near-perfect energy match. The word "intense" vs "energetic" are similar concepts but system does exact match only. Still ranks highest.

---

## Stress Test Surprises

### Paradox User Breakdown
User sets: ambient + chill mood + energy 0.95

This is contradictory. "Chill" mood implies low energy, but energy target is 0.95 (very high).

Spacewalk Thoughts (ambient, chill, 0.28) scores 3.33:
- Genre match: ambient == ambient ✓ → +2.0
- Mood match: chill == chill ✓ → +1.0
- Energy bonus: 1.0 - |0.28 - 0.95| = 0.33 → +0.33

**Discovery:** Genre/mood match are SO VALUABLE (+3.0 combined) that they override poor energy fit. This user gets matching vibe but WRONG energy level. Real problem.

---

### Indie Seeker: Missing Genre
User wants: indie rock + intense + 0.7 energy

Problem: Dataset has "indie pop" not "indie rock". Zero genre matches.

Falls back to mood-only matches (intense songs). Scores around 1.8 vs 3.9+ for matched profiles.

**Discovery:** Exact genre match is a blocker. Missing one genre cripples recommendations. System needs fuzzy matching or genre taxonomy.

---

## Patterns

1. Genre dominance is real. +2.0 points makes it hard to beat.
2. Exact mood matching is strict. "energetic" ≠ "intense" even if similar.
3. Energy bonus spreads recommendations when genre/mood miss.
4. Dataset size matters. 16 songs = limited diversity.
5. No lyrics, no context, no artist popularity. Just attributes.

---

## What Works Well

- Study Buddy profile gets perfect lofi recommendations
- Country Dreamer gets matching country songs
- Minimalist finds low-energy songs correctly
- Energy bonus prevents ranking from being all-or-nothing

## What Breaks

- Missing genres kill recommendations
- Contradictory preferences not caught
- No fuzzy genre matching (indie rock ≠ indie pop)
- Small dataset limits variety

---

## Weight Experiment Results

Changed weights: Genre 2.0→1.0, Energy 1.0→2.0

**Gym Rat (hip-hop + energetic):**
- Original: Street Cipher 2.99, Beat Drop Glory 2.95, Storm Runner 0.99
- Variant: Street Cipher 2.98, Beat Drop Glory 2.90, Storm Runner 1.98
- **Outcome:** Same top 3. Scores differ but ranking holds.

**Study Buddy (lofi + focused):**
- Original: Focus Flow 3.90, Library Rain 2.95, Midnight Coding 2.88
- Variant: Focus Flow 3.80, Library Rain 2.90, Midnight Coding 2.76
- **Outcome:** Same top 3. Scores differ but ranking holds.

**Insight:** Genre matches are SO dominant that halving them still preserves ranking. Energy weight doesn't overcome genre signal. Recommendation stability is good but also inflexible.
