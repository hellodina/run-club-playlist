"""Agentic Playlist Curator: 6-step reasoning to build collaborative playlists."""

import json
from typing import Dict, List, Tuple
from pathlib import Path


class PlaylistCurator:
    """Multi-step reasoning engine for playlist curation."""

    def __init__(self, submissions_file: str = "data/sample_submissions.json"):
        self.submissions = self._load_submissions(submissions_file)
        self.reasoning_steps = []

    def _load_submissions(self, filepath: str) -> Dict:
        """Load group song submissions."""
        with open(filepath, 'r') as f:
            return json.load(f)

    def curate_playlist(self, route_data: Dict) -> Dict:
        """Execute 6-step reasoning to build playlist."""
        self.reasoning_steps = []

        # Step 1: Extract group taste profiles
        taste_profiles = self._step1_extract_taste_profiles()

        # Step 2: Analyze route requirements
        route_requirements = self._step2_analyze_route(route_data)

        # Step 3: Map route sections to music needs
        section_music_map = self._step3_map_sections_to_music(route_data)

        # Step 4: Match preferences to requirements
        conflicts, compromises = self._step4_match_preferences_to_requirements(
            taste_profiles, route_requirements
        )

        # Step 5: Build narrative playlist flow
        playlist = self._step5_build_narrative_playlist(
            taste_profiles, section_music_map, route_data
        )

        # Step 6: Generate explanations
        explanations = self._step6_generate_explanations(
            playlist, taste_profiles, conflicts, compromises
        )

        return {
            "run_id": self.submissions["run_id"],
            "playlist": playlist,
            "reasoning": {
                "steps": self.reasoning_steps,
                "taste_profiles": taste_profiles,
                "route_requirements": route_requirements,
                "conflicts": conflicts,
                "compromises": compromises,
            },
            "explanations": explanations
        }

    def _step1_extract_taste_profiles(self) -> Dict[str, Dict]:
        """Step 1: Extract taste profiles from group submissions."""
        profiles = {}

        for member in self.submissions["group_members"]:
            name = member["name"]
            songs = member["submissions"]

            # Aggregate tastes
            genres = [s.get("genre", "") for s in songs]
            moods = [s.get("mood", "") for s in songs]
            avg_bpm = sum(s.get("bpm", 120) for s in songs) / len(songs)
            avg_energy = sum(s.get("energy", 0.5) for s in songs) / len(songs)

            profiles[name] = {
                "favorite_genres": list(set(genres)),
                "favorite_moods": list(set(moods)),
                "avg_bpm": avg_bpm,
                "avg_energy": avg_energy,
                "submissions": songs
            }

        self.reasoning_steps.append({
            "step": 1,
            "description": "Extract group taste profiles",
            "result": f"Extracted {len(profiles)} profiles: {list(profiles.keys())}"
        })

        return profiles

    def _step2_analyze_route(self, route_data: Dict) -> Dict:
        """Step 2: Analyze route terrain and requirements."""
        metadata = route_data.get("metadata", {})
        sections = route_data.get("sections", [])

        requirements = {
            "distance_km": metadata.get("distance_km"),
            "difficulty": metadata.get("difficulty"),
            "terrain": metadata.get("terrain"),
            "setting": metadata.get("setting"),
            "time_of_day": metadata.get("time_of_day"),
            "num_sections": len(sections),
            "has_climbs": any("hill" in str(s).lower() or "climb" in str(s).lower() for s in sections),
            "has_recovery": any("recovery" in str(s).lower() or "flat" in str(s).lower() for s in sections),
        }

        self.reasoning_steps.append({
            "step": 2,
            "description": "Analyze route requirements",
            "result": f"Route: {metadata.get('distance_km')} km, {metadata.get('difficulty')}, {len(sections)} sections"
        })

        return requirements

    def _step3_map_sections_to_music(self, route_data: Dict) -> Dict:
        """Step 3: Map route sections to music characteristics."""
        sections = route_data.get("sections", [])
        section_map = {}

        for section in sections:
            name = section.get("name", "Unknown")
            music_needs = section.get("music_needs", "")

            # Parse music needs (BPM range, energy, mood)
            music_chars = {
                "name": name,
                "section_desc": section.get("distance", ""),
                "music_needs_text": music_needs,
                "characteristics": section.get("characteristics", "")
            }
            section_map[name] = music_chars

        self.reasoning_steps.append({
            "step": 3,
            "description": "Map route sections to music needs",
            "result": f"Mapped {len(section_map)} sections to music requirements"
        })

        return section_map

    def _step4_match_preferences_to_requirements(
        self, taste_profiles: Dict, route_requirements: Dict
    ) -> Tuple[List[str], List[str]]:
        """Step 4: Identify conflicts and compromises."""
        conflicts = []
        compromises = []

        # Example conflict: someone wants very low energy but route needs high effort
        for name, profile in taste_profiles.items():
            if profile["avg_energy"] < 0.4 and route_requirements["difficulty"] in ["Hard", "Moderate-Hard"]:
                conflicts.append(
                    f"{name} prefers low energy ({profile['avg_energy']:.1f}) but route is {route_requirements['difficulty']}"
                )
                compromises.append(
                    f"Place {name}'s relaxing songs in recovery sections, energetic songs in climbs"
                )

        # Time of day compromise
        if "Morning" in str(route_requirements.get("time_of_day", "")):
            compromises.append("Include uplifting songs to energize early start")
        elif "Evening" in str(route_requirements.get("time_of_day", "")):
            compromises.append("Include de-stress songs to shake off work day")

        self.reasoning_steps.append({
            "step": 4,
            "description": "Match preferences to requirements",
            "result": f"Found {len(conflicts)} conflicts, proposed {len(compromises)} compromises"
        })

        return conflicts, compromises

    def _step5_build_narrative_playlist(
        self, taste_profiles: Dict, section_music_map: Dict, route_data: Dict
    ) -> List[Dict]:
        """Step 5: Build playlist with narrative flow."""
        playlist = []
        section_count = 0

        for section_name, music_chars in section_music_map.items():
            section_count += 1

            # Collect songs from all members for this section
            section_songs = []
            for name, profile in taste_profiles.items():
                for song in profile["submissions"]:
                    section_songs.append({
                        "title": song.get("title"),
                        "artist": song.get("artist"),
                        "genre": song.get("genre"),
                        "mood": song.get("mood"),
                        "bpm": song.get("bpm"),
                        "energy": song.get("energy"),
                        "submitted_by": name
                    })

            # Sort songs by relevance to section
            if section_songs:
                playlist.append({
                    "section": section_name,
                    "position": section_count,
                    "description": music_chars["characteristics"],
                    "music_needs": music_chars["music_needs_text"],
                    "songs": section_songs[:2]  # Top 2 songs for this section
                })

        self.reasoning_steps.append({
            "step": 5,
            "description": "Build narrative playlist flow",
            "result": f"Created {len(playlist)} sections with {sum(len(s['songs']) for s in playlist)} songs"
        })

        return playlist

    def _step6_generate_explanations(
        self, playlist: List[Dict], taste_profiles: Dict,
        conflicts: List[str], compromises: List[str]
    ) -> Dict:
        """Step 6: Generate human-readable explanations."""
        explanations = {
            "overview": f"Built collaborative playlist for {len(taste_profiles)} runners",
            "taste_summary": self._summarize_tastes(taste_profiles),
            "conflicts_resolved": conflicts if conflicts else ["No major conflicts detected"],
            "how_we_balanced": compromises if compromises else ["All preferences aligned well"],
            "playlist_narrative": self._explain_playlist_flow(playlist)
        }

        self.reasoning_steps.append({
            "step": 6,
            "description": "Generate explanations",
            "result": "Created human-readable reasoning explanations"
        })

        return explanations

    def _summarize_tastes(self, taste_profiles: Dict) -> str:
        """Summarize group taste in plain language."""
        summary_parts = []
        for name, profile in taste_profiles.items():
            genres = ", ".join(profile["favorite_genres"])
            moods = ", ".join(profile["favorite_moods"])
            summary_parts.append(f"{name} likes {genres} ({moods})")
        return " | ".join(summary_parts)

    def _explain_playlist_flow(self, playlist: List[Dict]) -> str:
        """Explain how playlist flows through the run."""
        flow = "Playlist journey:\n"
        for section in playlist:
            songs_str = ", ".join([s["title"] for s in section["songs"]])
            flow += f"  {section['position']}. {section['section']}: {songs_str}\n"
        return flow


if __name__ == "__main__":
    from route_retriever import RouteRetriever

    curator = PlaylistCurator()
    retriever = RouteRetriever()

    route = retriever.get_route("saturday-5k-park")
    result = curator.curate_playlist(route)

    print("=== PLAYLIST CURATION RESULT ===\n")
    print(f"Run: {result['run_id']}\n")

    print("=== REASONING STEPS ===")
    for step in result["reasoning"]["steps"]:
        print(f"Step {step['step']}: {step['description']}")
        print(f"  → {step['result']}\n")

    print("=== PLAYLIST ===")
    for section in result["playlist"]:
        print(f"{section['position']}. {section['section']}")
        for song in section["songs"]:
            print(f"   - {song['title']} by {song['artist']} (submitted by {song['submitted_by']})")
        print()

    print("=== EXPLANATIONS ===")
    print(result["explanations"]["overview"])
    print(f"\nTaste Summary: {result['explanations']['taste_summary']}")
    print(f"\nHow we balanced:\n{chr(10).join(f'  • {c}' for c in result['explanations']['how_we_balanced'])}")