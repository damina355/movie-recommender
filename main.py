# 🎬 Movie Recommender

movies = [
    {
        "title": "Interstellar",
        "genre": "sci-fi",
        "mood": "happy",
        "rating": 8.7,
        "description": "A science-fiction adventure about space, time, and family."
    },
    {
        "title": "Inception",
        "genre": "sci-fi",
        "mood": "excited",
        "rating": 8.8,
        "description": "A mind-bending story about dreams and reality."
    },
    {
        "title": "The Dark Knight",
        "genre": "action",
        "mood": "excited",
        "rating": 9.0,
        "description": "A superhero crime thriller featuring Batman and the Joker."
    },
    {
        "title": "The Pursuit of Happyness",
        "genre": "drama",
        "mood": "motivated",
        "rating": 8.0,
        "description": "An inspiring story about determination and overcoming difficulties."
    },
    {
        "title": "Forrest Gump",
        "genre": "drama",
        "mood": "happy",
        "rating": 8.8,
        "description": "A heartwarming story about the extraordinary life of Forrest."
    },
    {
        "title": "The Hangover",
        "genre": "comedy",
        "mood": "happy",
        "rating": 7.7,
        "description": "A comedy about friends dealing with the aftermath of a wild night."
    },
    {
        "title": "The Conjuring",
        "genre": "horror",
        "mood": "scared",
        "rating": 7.5,
        "description": "A supernatural horror story about a family experiencing strange events."
    },
    {
        "title": "The Notebook",
        "genre": "romance",
        "mood": "romantic",
        "rating": 7.8,
        "description": "A romantic drama about love, memories, and relationships."
    }
]


def get_recommendations(genre, mood):
    recommendations = []

    for movie in movies:
        if movie["genre"] == genre and movie["mood"] == mood:
            recommendations.append(movie)

    if len(recommendations) == 0:
        for movie in movies:
            if movie["genre"] == genre:
                recommendations.append(movie)

    return recommendations


def display_movies(recommendations):
    if len(recommendations) == 0:
        print("\nSorry, I couldn't find any movies for that genre.")
        return

    print("\n🎬 Your movie recommendations:")

    for movie in recommendations:
        print("\n" + movie["title"])
        print(f"⭐ Rating: {movie['rating']}/10")
        print(f"📝 {movie['description']}")


def main():
    print("🎬 Welcome to the Movie Recommender!")
    print("------------------------------------")

    while True:
        genre = input("\nWhat genre do you like? ").strip().lower()
        mood = input("What mood? ").strip().lower()

        recommendations = get_recommendations(genre, mood)
        display_movies(recommendations)

        again = input("\nWould you like another recommendation? (yes/no): ")
        
        if again.strip().lower() != "yes":
            print("\nThanks for using the Movie Recommender! 🍿")
            break


main()