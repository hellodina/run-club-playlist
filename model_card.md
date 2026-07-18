# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name  

**VibeFinder 1.0**  

---

## 2. Intended Use  

VibeFinder suggests songs based on user taste (genre, mood, energy). Built for classroom learning, not production use.

Assumes user can articulate their taste in 3 dimensions. Works best for users with clear genre preference. Not designed for real-world discovery (which needs collaborative filtering, trends, artist data, etc.).  

---

## 3. How the Model Works  

User gives 3 inputs: favorite genre, favorite mood, target energy (0=mellow, 1=intense).

System scores each song:
- Genre match? +2.0 points
- Mood match? +1.0 point
- Energy close to target? 0 to 1.0 bonus (closer = higher)

Example: User wants pop + happy + energy 0.8. Song "Sunrise City" (pop, happy, 0.82 energy) scores 3.98 (2.0 + 1.0 + 0.98).

Songs ranked by score. Top 5 returned with explanations of why they ranked.

No ML. No learning. Pure rule-based scoring. Algorithm recipe locked in code.

---

## 4. Data  

16 songs total. 10 starter + 6 new (added hip-hop, country, R&B, dreamy, melancholic, uplifting moods).

Genres: pop (2), lofi (3), rock (1), ambient (1), jazz (1), synthwave (1), indie pop (1), hip-hop (2), country (2), R&B (2).

Moods: happy, chill, intense, moody, relaxed, focused, dreamy, melancholic, uplifting.

Missing: Classical, electronic, K-pop, reggae, metal. Missing moods: sad, angry, nostalgic, euphoric.

No audio features. No lyrical content. No artist metadata. No popularity metrics.

Dataset hand-picked, not representative of real music ecosystem.  

---

## 5. Strengths  

Works well for users with exact genre match in dataset. Genre Rat (hip-hop) and Study Buddy (lofi) get good recommendations.

Energy bonus helps when genre/mood miss. Prevents all-or-nothing scoring.

Explanations show WHY each song ranked. Transparency matters.

Stable. Changing weights doesn't flip ranking (good for confidence, bad for flexibility).  

---

## 6. Limitations and Bias 

System only uses genre, mood, energy. Misses artist, lyrics, cultural context, trends.

Genre matching too strict. Exact match required. "Indie rock" ≠ "indie pop". Users seeking missing genres get no match bonus.

Mood matching exact. "Energetic" ≠ "intense" even though similar. Limits flexibility.

Energy bonus continuous but weak (max +1.0) vs genre match (+2.0). Genre dominates everything.

Dataset small (16 songs) and unbalanced. Pop has 2 songs, R&B has 2, but some genres sparse. Small pool limits diversity for any user.

Energy targets vs moods can contradict. User asked for "chill" mood + 0.95 energy gets high-energy chill songs. System doesn't catch conflict.

No artist deduplication. Top 5 could be 5 songs from same artist if they all rank high.

User preference tied to exact CSV values. Preference outside dataset range (e.g., energy 1.1) behaves unexpectedly.  

---

## 7. Evaluation  

Tested 6 profiles total:

**3 Standard profiles:**
- Gym Rat (hip-hop, energetic, 0.9): Gets hip-hop songs ✓
- Study Buddy (lofi, focused, 0.3): Gets lofi songs ✓
- Country Dreamer (country, dreamy, 0.4): Gets country songs ✓

**3 Stress test profiles:**
- Paradox User (ambient, chill, 0.95 energy): Contradictory prefs exposed. Genre match wins despite energy conflict.
- Indie Seeker (indie rock, intense, 0.7): No genre match in dataset. Fails hard. Falls back to mood only.
- Minimalist (ambient, dreamy, 0.1): Works well. Finds low-energy songs.

Surprise: Indie Seeker with missing genre gets ~1/3 score of matched users. Genre dominance real.

Weight experiment: Halving genre + doubling energy kept same top 3 for all tested profiles. Ranking stable.

---

## 8. Future Work  

Fuzzy genre matching. "Indie rock" should partially match "indie pop". Use substring or category hierarchy.

Catch contradictory preferences. Warn if user asks for "chill" mood + high energy.

Add artist deduplication. Don't return 3 songs from same artist.

Expand dataset. 16 songs tiny. Need 100+ for real testing.

Add popularity/recency. Should old songs rank same as new hits?

Collaborative filtering. Learn from other users' taste, not just song attributes.

Lyrical analysis. Current system ignores what songs are about.  

---

## 9. Personal Reflection  

Building VibeFinder showed me that "AI recommendations" are mostly math on attributes, not magic. Every ranking is a weighted sum. Every recommendation has reasons.

Biggest surprise: How much one design choice matters. Genre gets 2x more weight than mood. Half the time it determined everything. Change one number from 2.0 to 1.0 and you might think it breaks. It doesn't. The ranking stays same. Inflexibility is baked in early.

Missing genres broke the system hard. User wanted indie rock, dataset had indie pop. No match = score tanked. Real Spotify doesn't work this way. They have millions of songs AND they learn from other users' behavior, not just attributes. My system is "content-based filtering" (look at what the song is) vs "collaborative filtering" (look at what users like).

Contradictions exposed gaps. Ask for chill + high energy, system doesn't complain. It just ranks. A real system might ask "are you sure?" or warn "these are opposites."

Using AI helped. I asked Claude to generate songs for my dataset, design the scoring logic, test edge cases. But I had to verify everything. One generated song had energy 1.2 (impossible). Generated explanations sometimes made sense, sometimes didn't. I learned to prompt carefully: "Show me the math" not "make it work."

Cleaned-up data matters. My CSV has consistent types, known ranges. Real music data is messy. Artists have 100 spellings. Genres overlap (metal-rock, indie-rock-alternative). Energy on 0-1 scale? Real platforms use 0-100 or category tags.

This changed how I think about Spotify playlists. What I thought was "Spotify knows me" is partly algorithmic luck. If Spotify's weights say "genre > mood" and I happen to love one genre, I'll get great recs. If I want an undersupported genre, I'm invisible. Real services fix this with collaborative data (what similar users liked) and editorial teams (humans pick too).

Small dataset = small insights. With 16 songs I can't really test filter bubbles or diversity failures. Real Spotify has millions. At scale, biases compound. If the algorithm favors pop, pop gets promoted more, gets more listens, climbs metrics, gets promoted more. My system just ranks once and stops.  
