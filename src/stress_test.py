"""Stress test recommender with edge case profiles."""

from src.recommender import load_songs, recommend_songs
from src.test_profiles import STRESS_TEST_PROFILES


def main() -> None:
    songs = load_songs("data/songs.csv")

    print("\n" + "="*70)
    print("STRESS TEST: EDGE CASE PROFILES")
    print("="*70)

    for profile in STRESS_TEST_PROFILES:
        user_prefs = {
            'favorite_genre': profile['favorite_genre'],
            'favorite_mood': profile['favorite_mood'],
            'target_energy': profile['target_energy']
        }

        print(f"\n[{profile['name']}]")
        print(f"Genre: {profile['favorite_genre']} | Mood: {profile['favorite_mood']} | Energy: {profile['target_energy']}")
        print("-" * 70)

        recs = recommend_songs(user_prefs, songs, k=5)

        for i, (song, score, explanation) in enumerate(recs, 1):
            print(f"{i}. {song['title']} — {score:.2f}")
            print(f"   {explanation}\n")


if __name__ == "__main__":
    main()
