"""Run Club Playlist AI: Main orchestrator."""

import sys
import json
from route_retriever import RouteRetriever
from playlist_curator import PlaylistCurator


def format_playlist_output(result: dict) -> str:
    """Format playlist result as readable output."""
    output = []

    output.append("=" * 80)
    output.append(f"🎵 RUN CLUB PLAYLIST: {result['run_id']}")
    output.append("=" * 80)

    # Explanations
    output.append("\n📊 PLAYLIST OVERVIEW")
    output.append("-" * 80)
    output.append(result["explanations"]["overview"])
    output.append(f"\nTaste Summary:\n{result['explanations']['taste_summary']}")

    # Conflicts and resolutions
    if result["reasoning"]["conflicts"]:
        output.append("\n⚠️  CHALLENGES IDENTIFIED")
        output.append("-" * 80)
        for conflict in result["reasoning"]["conflicts"]:
            output.append(f"  • {conflict}")

    if result["explanations"]["how_we_balanced"]:
        output.append("\n✨ HOW WE BALANCED THEM")
        output.append("-" * 80)
        for compromise in result["explanations"]["how_we_balanced"]:
            output.append(f"  • {compromise}")

    # The Playlist
    output.append("\n🎶 YOUR PLAYLIST")
    output.append("-" * 80)
    for section in result["playlist"]:
        output.append(f"\n[{section['position']}] {section['section'].upper()}")
        output.append(f"    Section: {section.get('description', section['section'])}")
        output.append(f"    Music needs: {section['music_needs']}")
        output.append("    Songs:")
        for song in section["songs"]:
            output.append(f"      • {song['title']} — {song['artist']} (by {song['submitted_by']})")

    # AI Reasoning
    output.append("\n🤖 HOW THE AI REASONED")
    output.append("-" * 80)
    for step in result["reasoning"]["steps"]:
        output.append(f"Step {step['step']}: {step['description']}")
        output.append(f"  → {step['result']}")

    output.append("\n" + "=" * 80)
    return "\n".join(output)


def main():
    """Orchestrate playlist curation."""
    # Configuration
    default_route = "saturday-5k-park"

    # Get route from command line or use default
    route_id = sys.argv[1] if len(sys.argv) > 1 else default_route

    try:
        # Step 1: Retrieve route data (RAG)
        print(f"📍 Loading route: {route_id}...")
        retriever = RouteRetriever()
        route_data = retriever.get_route(route_id)

        # Step 2: Curate playlist (Agentic Reasoning)
        print("🤖 Running agentic playlist curator...")
        curator = PlaylistCurator()
        result = curator.curate_playlist(route_data)

        # Step 3: Format and display output
        output = format_playlist_output(result)
        print(output)

        # Step 4: Save to file for reproducibility
        output_file = f"output_{route_id}_playlist.json"
        with open(output_file, 'w') as f:
            json.dump(result, f, indent=2)
        print(f"✅ Playlist saved to: {output_file}")

        return result

    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        print(f"\nAvailable routes:")
        retriever = RouteRetriever()
        for route_name in retriever.load_all_routes().keys():
            print(f"  - {route_name}")
        sys.exit(1)


if __name__ == "__main__":
    main()
