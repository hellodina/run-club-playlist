"""CLI runner for Music Recommender."""

from src.recommender import load_songs, recommend_songs
from src.test_profiles import ALL_PROFILES


def main() -> None:
    songs = load_songs("data/songs.csv")

    for profile in ALL_PROFILES:
        user_prefs = {
            'favorite_genre': profile['favorite_genre'],
            'favorite_mood': profile['favorite_mood'],
            'target_energy': profile['target_energy']
        }

        print(f"\n{'='*60}")
        print(f"Profile: {profile['name']}")
        print(f"Taste: {profile['favorite_genre']}, {profile['favorite_mood']}, energy {profile['target_energy']}")
        print(f"{'='*60}\n")

        recs = recommend_songs(user_prefs, songs, k=5)

        for i, (song, score, explanation) in enumerate(recs, 1):
            print(f"{i}. {song['title']} ({song['artist']})")
            print(f"   Score: {score:.2f}")
            print(f"   {explanation}\n")


if __name__ == "__main__":
    main()
