"""CLI runner with formatted table output."""

from src.recommender import load_songs, recommend_songs
from src.test_profiles import ALL_PROFILES


def format_table(recommendations, profile_name):
    """Format recommendations as ASCII table."""
    print(f"\n{'─'*90}")
    print(f"  {profile_name.upper()}")
    print(f"{'─'*90}")
    print(f"{'Rank':<6} {'Title':<25} {'Artist':<20} {'Score':<8} {'Reasons'}")
    print(f"{('─'*5):<6} {('─'*24):<25} {('─'*19):<20} {('─'*7):<8} {('─'*35)}")

    for i, (song, score, explanation) in enumerate(recommendations, 1):
        # Truncate long strings for table readability
        title = song['title'][:23] if len(song['title']) > 23 else song['title']
        artist = song['artist'][:18] if len(song['artist']) > 18 else song['artist']
        reasons = explanation[:35] if len(explanation) > 35 else explanation

        print(f"{i:<6} {title:<25} {artist:<20} {score:>6.2f}  {reasons}")

    print(f"{'─'*90}\n")


def main() -> None:
    songs = load_songs("data/songs.csv")

    print("\n" + "="*90)
    print("VIBE FINDER 1.0 — MUSIC RECOMMENDER SIMULATION")
    print("="*90)

    for profile in ALL_PROFILES:
        user_prefs = {
            'favorite_genre': profile['favorite_genre'],
            'favorite_mood': profile['favorite_mood'],
            'target_energy': profile['target_energy']
        }

        recs = recommend_songs(user_prefs, songs, k=5)
        format_table(recs, f"{profile['name']} ({profile['favorite_genre']}, {profile['favorite_mood']}, energy {profile['target_energy']})")


if __name__ == "__main__":
    main()
