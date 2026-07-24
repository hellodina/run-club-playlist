# 🎵 Run Club Playlist AI

## Base Project
**Extended from:** VibeFinder 1.0 (Music Recommender Simulation, Module 3)

VibeFinder scored songs on genre, mood, energy for individual users. Run Club Playlist AI transforms it into a **collaborative, route-aware playlist curator** for running groups. Members submit songs asynchronously. AI curates a playlist that balances everyone's taste AND matches route terrain/environment.

---

## Overview

Run Club Playlist AI builds **collaborative playlists** for running groups.

**Problem:** Run clubs need music that works for the GROUP and the ROUTE, not just individual taste.

**Solution:** RAG + Agentic reasoning that retrieves route data, analyzes group preferences, uses 6-step reasoning to balance preferences against route, outputs narrative playlist with transparent explanations.

---

## Architecture

See: `diagrams/architecture.mmd`

**Data Flow:**
```
Input Layer:
  • 🏃 Group song submissions (2-3 per runner)
  • 📍 Route characteristics (distance, terrain, elevation, time of day)
  • ⏰ Run context (pace, difficulty)
        ↓
RAG Layer (Retrieval-Augmented Generation):
  • Retrieve route details from /data/routes/
  • Retrieve song metadata from submissions
        ↓
Agentic Reasoning (6 Steps):
  Step 1. Extract group taste profiles
  Step 2. Analyze route requirements
  Step 3. Map route sections to music needs
  Step 4. Match preferences to requirements (find conflicts)
  Step 5. Build narrative playlist flow
  Step 6. Generate human-readable explanations
        ↓
Output Layer:
  • 🎵 Final playlist (ordered by route sections)
  • ✨ Explanations (why each section works)
  • 🤖 Reasoning trace (all 6 steps visible)
```

---

## Setup

### Prerequisites
- Python 3.7+
- No external dependencies

### Install

```bash
git clone https://github.com/hellodina/run-club-playlist.git
cd run-club-playlist

# Optional: virtual environment
python3 -m venv .venv
source .venv/bin/activate
```

### Run

```bash
# Default route (Saturday 5K park)
python3 src/main.py

# Other routes
python3 src/main.py sunday-halfmarathon-hilly
python3 src/main.py weekday-10k-tempo
```

Available routes:
- `saturday-5k-park` — Easy 5K, scenic, flat
- `sunday-halfmarathon-hilly` — Hard 21.1K, mountain trails, 500m elevation
- `weekday-10k-tempo` — Moderate 10K, urban, tempo effort

---

## Sample Execution Output

### Command
```bash
python3 src/main.py saturday-5k-park
```

### Output (excerpt)

```
📍 Loading route: saturday-5k-park...
🤖 Running agentic playlist curator...
================================================================================
🎵 RUN CLUB PLAYLIST: saturday-5k-park
================================================================================

📊 PLAYLIST OVERVIEW
Built collaborative playlist for 3 runners

Taste Summary:
Sarah likes folk, indie (uplifting, determined) | Alex likes hip-hop, electronic (energetic, confident) | Jordan likes lofi, pop (celebratory, relaxed)

✨ HOW WE BALANCED THEM
  • All preferences aligned well

🎶 YOUR PLAYLIST

[1] WARM-UP
    Section: Start at park entrance, gentle warm-up
    Music needs: Build momentum, 120-130 BPM, uplifting
    Songs:
      • Morning Light — Indie Sunrise (by Sarah)
      • Steady Climb — Acoustic Trails (by Sarah)

[2] MID-RUN
    Section: Scenic overlooks, 2 gentle climbs
    Music needs: Steady energy, 130-140 BPM, driving
    Songs:
      • High Energy Beats — Electronic Pulse (by Alex)
      • Urban Flow — Hip Hop Heroes (by Alex)

[3] STRETCH
    Section: Recovery section, scenic water views
    Music needs: Moderate energy, 120-130 BPM, conversational
    Songs:
      • Chill Vibes — Lofi Beats (by Jordan)
      • Victory Lap — Pop Champions (by Jordan)

[4] FINISH
    Section: Downhill to finish, celebratory
    Music needs: Celebratory, 140+ BPM, energetic
    Songs:
      • Victory Lap — Pop Champions (by Jordan)
      • High Energy Beats — Electronic Pulse (by Alex)

🤖 HOW THE AI REASONED
Step 1: Extract group taste profiles
  → Extracted 3 profiles: ['Sarah', 'Alex', 'Jordan']
Step 2: Analyze route requirements
  → Route: 5.0 km, Easy, 4 sections
Step 3: Map route sections to music needs
  → Mapped 4 sections to music requirements
Step 4: Match preferences to requirements
  → Found 0 conflicts, proposed 0 compromises
Step 5: Build narrative playlist flow
  → Created 4 sections with 8 songs
Step 6: Generate explanations
  → Created human-readable reasoning explanations

================================================================================
✅ Playlist saved to: output_saturday-5k-park_playlist.json
```

---

## Design Decisions

**RAG over Fine-Tuning:** Route context is external data. Retrieval lets new routes be added without retraining.

**6-Step Reasoning:** Multi-step makes decisions transparent. Users see Step 1, Step 4, etc. Builds trust.

**Asynchronous Submissions:** Real run clubs can't debate pre-run. Members submit throughout week; AI curates Friday.

**JSON Output:** Captures full reasoning + playlist. Reproducible, text-based evidence.

**Route Sections as Core:** A song fits THIS hill, not the whole run. More realistic.

---

## Testing

### What Works
- ✅ Route retrieval: Loads 3 routes correctly
- ✅ Taste extraction: Identifies preferences
- ✅ 6-step reasoning: All steps execute
- ✅ Playlist structure: Matches sections
- ✅ Reproducibility: JSON captures trace
- ✅ Multiple routes: Works on 5K, 10K, half-marathon

### Known Limits
- Conflict detection basic (energy vs difficulty only)
- Song selection simple (top N). Could use similarity metrics.
- Explanations template-based. Could use Claude API.
- No diversity penalty. Could repeat artists.

---

## AI Collaboration

### Helpful Suggestions
- 6-step reasoning structure (transparency)
- Realistic route descriptions (actual BPMs for effort)
- Route sections mapping (music needs tied to terrain)

### What I Verified/Fixed
- Route parsing failed on markdown bold (**5 km**) — added string cleaning
- Song selection too simple (all Sarah's) — pulled from all members
- No conflict detection — added energy vs difficulty checks

### Limitations Acknowledged
- No Spotify/Strava integration (would need auth)
- Routes hand-written, not from real APIs
- No Collaborative Filtering
- Edge case: Opposite preferences on climbs — flags but doesn't perfectly resolve

---

## Files

```
run-club-playlist/
├── diagrams/
│   └── architecture.mmd
├── data/
│   ├── routes/
│   │   ├── saturday-5k-park.md
│   │   ├── sunday-halfmarathon-hilly.md
│   │   └── weekday-10k-tempo.md
│   └── sample_submissions.json
├── src/
│   ├── route_retriever.py      (RAG retrieval)
│   ├── playlist_curator.py     (Agentic 6-step)
│   └── main.py                 (Orchestrator)
├── README.md
└── model_card.md
```

---

## Reflection

VibeFinder 1.0 was ranking. Run Club Playlist AI is negotiation.

When I made the 6 steps explicit, system became trustworthy. Users see Step 4 (match preferences to requirements) and understand why songs landed where they did. Transparency > accuracy.

Route context mattered more than expected. Great 5K song might be terrible for 500m elevation. Real constraints reshape what "good taste" means.

What's next: Claude API for personal explanations. Learn from feedback (did playlist work?). Closed loop beats one-shot curation.