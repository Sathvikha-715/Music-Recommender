import pandas as pd

df = pd.read_csv("dataset.csv")

SONG_COL = "Track"
ARTIST_COL = "Artist"
POPULARITY_COL = "Stream"

def recommend_popular(n=5):
    top = df.sort_values(by=POPULARITY_COL, ascending=False).head(n)

    print("\n🔥 Top Popular Songs:")
    for i, row in enumerate(top.iterrows(), 1):
        song = row[1][SONG_COL]
        artist = row[1][ARTIST_COL]
        print(f"{i}. {song} - {artist}")
