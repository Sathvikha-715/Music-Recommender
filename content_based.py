import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
df = pd.read_csv("dataset.csv")

# Correct column names (EXACTLY as in your dataset)
SONG_COL = "Track"
ARTIST_COL = "Artist"

# Combine artist and track
df["combined"] = df[ARTIST_COL].fillna("") + " " + df[SONG_COL].fillna("")

# Convert text to vectors
tfidf = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf.fit_transform(df["combined"])

# Compute similarity
similarity = cosine_similarity(tfidf_matrix)

def recommend(song_name, n=5):
    if song_name not in df[SONG_COL].values:
        print("❌ Song not found in dataset!")
        print("👉 Tip: Copy the song name exactly from the Track column in Excel.")
        return

    idx = df[df[SONG_COL] == song_name].index[0]

    scores = list(enumerate(similarity[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    print("\n🎧 Recommended Songs:")
    count = 0
    for i in scores[1:]:
        song = df.iloc[i[0]][SONG_COL]
        artist = df.iloc[i[0]][ARTIST_COL]
        print(" -", song, "by", artist)
        count += 1
        if count == n:
            break
