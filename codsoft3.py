import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies = pd.DataFrame({
    'title': [
        'Inception',
        'Interstellar',
        'The Dark Knight',
        'Titanic',
        'The Notebook',
        'Avengers: Endgame'
    ],
    'genre': [
        'Sci-Fi Thriller',
        'Sci-Fi Adventure',
        'Action Crime',
        'Romance Drama',
        'Romance Drama',
        'Action Sci-Fi'
    ]
})

vectorizer = CountVectorizer()
genre_matrix = vectorizer.fit_transform(movies['genre'])

similarity = cosine_similarity(genre_matrix)

def recommend(movie_title, top_n=3):
    try:
        movie_index = movies[movies['title'] == movie_title].index[0]

        scores = list(enumerate(similarity[movie_index]))

        scores = sorted(scores, key=lambda x: x[1], reverse=True)

        scores = scores[1:top_n+1]

        recommendations = [movies.iloc[i[0]]['title'] for i in scores]

        return recommendations

    except IndexError:
        return ["Movie not found"]

favorite_movie = input("Enter your favorite movie:")
print("Recommendations for", favorite_movie)
for movie in recommend(favorite_movie):
    print("-", movie)
