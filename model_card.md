# 🎧 Model Card: Run Club Playlist AI

## 1. Model Name

**RunSync 1.0** — Collaborative, route-aware playlist curator.

---

## 2. Intended Use

RunSync suggests songs for run clubs. Groups submit preferences asynchronously (throughout week). AI curates playlist for specific route (Friday night). Designed for 2-5 runners on documented routes.

**Assumptions:** Users articulate taste in genre/mood. Routes have documented characteristics. Goal is GROUP harmony.

**NOT for:** Individual recommendations, real-time personalization, substitute for human DJ, 20+ person groups, undocumented routes.

---

## 3. How It Works

**Input:** Route ID + group submissions (2-3 songs per person).

**6-step reasoning:**
1. Extract taste profiles — Parse submissions, find patterns per person
2. Analyze route — Read terrain, identify climb/recovery/finish sections
3. Map sections — Determine music needs per section (BPM, energy, tone)
4. Match preferences to requirements — Find conflicts (low energy person + climbing route)
5. Build playlist — Order songs by section, pull from ALL group members
6. Generate explanations — Plain language: why each song landed there

**Example:** 5K with climbs. Sarah wants low energy. Step 4 flags conflict. Step 5 places her songs in recovery sections. Step 6 explains: "Respects Sarah's chill taste + matches the downhill finish."

---

## 4. Data

**Submissions:** 3 group members, 2 songs each.

**Routes:** 3 markdown files in `/data/routes/`. Include terrain, sections, BPM ranges, difficulty, time of day.

**Features:** Genre, mood, BPM, energy (0-1), artist, submitter name.

**Coverage:** Pop, hip-hop, electronic, lofi, indie, folk, acoustic, country, R&B. Happy, energetic, chill, determined, celebratory, relaxed, dreamy, melancholic, uplifting.

**Gaps:** No classical, reggae, mashups. No sad/angry. No artist popularity. No real Strava/Spotify metadata.

---

## 5. Strengths

✅ **Transparent reasoning:** All 6 steps shown. Users see WHY their songs landed where.

✅ **Route-aware:** Understands climbs ≠ recoveries. Adapts music to terrain.

✅ **Collaborative:** Pulls from ALL group members. Not dictatorial.

✅ **Conflict-conscious:** Flags mismatches (preference vs terrain). Proposes compromises.

✅ **Reproducible:** Full reasoning + playlist saved to JSON.

✅ **Works across types:** Same logic handles 5K, 10K, half-marathon.

---

## 6. Limitations and Bias

**Conflict detection too simple.** Only energy vs difficulty. Misses mood conflicts (enthusiastic vs reflective), genre saturation (same artist repeated).

**Asynchronous is inflexible.** Built Friday; run Saturday. No in-the-moment feedback. Weather changes? Can't re-curate.

**Song selection basic.** Top N per section. No similarity metrics. Could pick songs that don't flow together.

**Route context incomplete.** No weather, altitude physiology, cultural significance. Just distance + elevation.

**Group size limits.** Tested with 3. What about 20? One outlier with very different taste?

**Bias toward submissions.** Can only recommend submitted songs. Can't suggest "electronic might work for climbs" based on what others prefer.

**Language/culture assumptions.** "Energetic," "chill" are cultural. Different cultures define differently.

**No accessibility.** Doesn't account for hearing loss, sensory sensitivities, runners recovering from injury (might want low BPM to keep pace easy, not because they "like chill music").

---

## 7. Evaluation

**Testing:** Ran on 3 routes. All completed without crashing. Outputs sensible.

**Taste extraction:** Correctly parsed 3 members. Identified unique genres/moods per person.

**Conflict detection:** Found 0 conflicts in test set (preferences aligned with route difficulty). Real scenarios would find more.

**Playlist structure:** Matched sections to songs. Warm-up appropriate for start. Finish celebratory.

**Reasoning transparency:** All 6 steps executed + shown + saved to JSON.

**Surprise:** Song selection simpler than expected. Just top 2 per section. Real system needs similarity metrics, diversity checks, flow analysis.

---

## 8. Future Work

1. **Conflict resolution:** Claude API for nuanced compromises, not templates
2. **Similarity metrics:** Find songs matching taste + suitable for section
3. **Diversity penalty:** Track artists; don't repeat
4. **Real data:** Strava routes, Spotify songs (need auth)
5. **Feedback loop:** "Did this playlist work?" Learn what succeeds
6. **Accessibility:** Ask about hearing loss, sensory needs
7. **Collaborative filtering:** Learn from other run clubs' choices

---

## 9. Personal Reflection

### What I Learned

VibeFinder was ranking. RunSync is negotiation.

6-step reasoning forces clarity. Step 4 (match preferences to requirements) is where problem-solving actually happens. Can't hide behind "the algorithm decided" when users see all steps.

Route context changes everything. What makes a "good song" depends on WHERE. Recommendations aren't universal; they're contextual.

### How I Used AI (Claude)

**Helpful:** 6-step reasoning structure. I'd started monolithic. Claude suggested breaking into steps with outputs. Made system trustworthy.

**Flawed:** Claude suggested Spotipy library for real data. Project is for demo, not production. Adding dependencies complicates setup. I declined, kept local JSON/markdown. Right call.

**I verified:** Claude generated route descriptions and BPMs. But I checked: Is 140 BPM realistic for climbs? Right vibe descriptor? Adjusted after verification.

### My System's Honest Limits

Works for 3 people on planned route. Breaks at scale (20 runners), in chaos (weather change), with outliers (one person, different taste).

Real problem-solving = honest about what you can't do. This system balances known preferences against known routes. Can't learn, can't adapt in real-time, can't handle truly novel situations.

Most worried about: System assumes all runners have same physical capacity. If someone's recovering from injury, low-BPM preference means "run easy, not crash," not "I like chill music." System conflates preference with capability. Could misrecommend.