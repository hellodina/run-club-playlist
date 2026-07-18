"""Compare original recommender vs variant (altered weights)."""

from src.recommender import load_songs, recommend_songs
from src.recommender_variant import recommend_songs_variant
from src.test_profiles import ALL_PROFILES


def main() -> None:
    songs = load_songs("data/songs.csv")

    print("\n" + "="*80)
    print("WEIGHT EXPERIMENT: Original vs Variant (Energy 2x, Genre 0.5x)")
    print("="*80)

    test_profiles = [ALL_PROFILES[0], ALL_PROFILES[1]]  # Gym Rat, Study Buddy

    for profile in test_profiles:
        user_prefs = {
            'favorite_genre': profile['favorite_genre'],
            'favorite_mood': profile['favorite_mood'],
            'target_energy': profile['target_energy']
        }

        print(f"\n\n{'─'*80}")
        print(f"PROFILE: {profile['name']}")
        print(f"{'─'*80}")

        # Original
        orig = recommend_songs(user_prefs, songs, k=3)
        print("\n[ORIGINAL] Genre 2.0, Mood 1.0, Energy 1.0")
        for i, (song, score, explanation) in enumerate(orig, 1):
            print(f"  {i}. {song['title']} — {score:.2f}")

        # Variant
        var = recommend_songs_variant(user_prefs, songs, k=3)
        print("\n[VARIANT] Genre 1.0, Mood 1.0, Energy 2.0")
        for i, (song, score, explanation) in enumerate(var, 1):
            print(f"  {i}. {song['title']} — {score:.2f}")

        # Compare
        orig_titles = [s[0]['title'] for s in orig]
        var_titles = [s[0]['title'] for s in var]
        same = sum(1 for o, v in zip(orig_titles, var_titles) if o == v)
        print(f"\n  Match: {same}/3 songs same")


if __name__ == "__main__":
    main()
