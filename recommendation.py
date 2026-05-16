# Simple Recommendation System

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Movie Dataset
movies = [
    "Avengers Action Superhero",
    "Batman Action Dark",
    "Superman Hero Action",
    "Titanic Romance Drama",
    "Notebook Romance Love",
    "Interstellar Space SciFi",
    "Gravity Space SciFi",
    "Conjuring Horror Ghost",
    "Insidious Horror Thriller"
]

# Movie Names
movie_names = [
    "Avengers",
    "Batman",
    "Superman",
    "Titanic",
    "Notebook",
    "Interstellar",
    "Gravity",
    "Conjuring",
    "Insidious"
]

# Convert Text to Numbers
cv = CountVectorizer()

movie_vectors = cv.fit_transform(movies)

# Find Similarity
similarity = cosine_similarity(movie_vectors)

# Recommend Function
def recommend(movie):

    movie = movie.lower()

    if movie.capitalize() not in movie_names:
        print("Movie not found.")
        return

    index = movie_names.index(movie.capitalize())

    scores = list(enumerate(similarity[index]))

    sorted_scores = sorted(scores, key=lambda x: x[1], reverse=True)

    print("\nRecommended Movies:\n")

    count = 0

    for item in sorted_scores:

        movie_index = item[0]

        if movie_index != index:

            print(movie_names[movie_index])

            count += 1

        if count == 3:
            break


# User Input
print("🎬 Movie Recommendation System")

user_movie = input("Enter movie name: ")

recommend(user_movie)