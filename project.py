favourite_movies = [
    {
        "title": "The Lord of the Rings: The Fellowship of the Ring",
        "year": 2001,
        "rating": 8.9,
        "description": "A meek Hobbit from the Shire and eight companions set out on a journey to destroy the powerful One Ring and save Middle-earth.",
    },
    {
        "title": "The Hobbit: An Unexpected Journey",
        "year": 2012,
        "rating": 7.8,
        "description": "A reluctant Hobbit, Bilbo Baggins, sets out to the Lonely Mountain with a spirited group of dwarves to reclaim their mountain home, Erebor, from the dragon Smaug.",
    },
    {
        "title": "Band of Brothers",
        "year": 2001,
        "rating": 9.4,
        "description": "The story of Easy Company of the US Army 101st Airborne Division and their mission in World War II from Operation Overlord to V-J Day.",        
    },
    {
        "title": "Pulp Fiction",
        "year": 1994,
        "rating": 8.8,
        "description": "The lives of two mob hitmen, a boxer, a gangster and his wife, and a pair of diner bandits intertwine in four tales of violence and redemption.",
    },
]
 
 
# 1. & 2. Specific data with context
print("The title of the first movie is:", favourite_movies[0]["title"])
print("The release year of the second movie is:", favourite_movies[1]["year"])
print("The IMDb rating of the third movie is:", favourite_movies[2]["rating"])
print("The short description of the fourth movie is:", favourite_movies[3]["description"])
 
 
# 3. Add directors, writers, actors, and genres as lists to each movie dictionary
favourite_movies[0]["directors"] = ["Peter Jackson"]
favourite_movies[0]["writers"] = ["J.R.R. Tolkien", "Fran Walsh", "Philippa Boyens", "Peter Jackson"]
favourite_movies[0]["actors"] = ["Elijah Wood", "Ian McKellen", "Viggo Mortensen", "Sean Astin"]
favourite_movies[0]["genres"] = ["Adventure", "Fantasy", "Action"]
 
favourite_movies[1]["directors"] = ["Peter Jackson"]
favourite_movies[1]["writers"] = ["Fran Walsh", "Philippa Boyens", "Peter Jackson", "Guillermo del Toro", "J.R.R. Tolkien"]
favourite_movies[1]["actors"] = ["Martin Freeman", "Ian McKellen", "Richard Armitage", "Andy Serkis"]
favourite_movies[1]["genres"] = ["Adventure", "Fantasy"]
 
favourite_movies[2]["directors"] = ["David Frankel", "Mikael Salomon", "Tom Hanks", "David Leland", "Richard Loncraine", "David Nutter", "Phil Alden Robinson", "Tony To"]
favourite_movies[2]["writers"] = ["Stephen E. Ambrose", "Erik Jendresen", "Tom Hanks", "John Orloff", "E. Max Frye", "Graham Yost", "Bruce C. McKenna"]
favourite_movies[2]["actors"] = ["Damian Lewis", "Ron Livingston", "Donnie Wahlberg", "Scott Grimes"]
favourite_movies[2]["genres"] = ["Drama", "History", "War"]
 
favourite_movies[3]["directors"] = ["Quentin Tarantino"]
favourite_movies[3]["writers"] = ["Quentin Tarantino", "Roger Avary"]
favourite_movies[3]["actors"] = ["John Travolta", "Uma Thurman", "Samuel L. Jackson", "Bruce Willis"]
favourite_movies[3]["genres"] = ["Crime", "Drama"]
 
 
# 4. Present additional data
print("The lead director of the first movie is:", favourite_movies[0]["directors"][0])
print("The lead writer of the second movie is:", favourite_movies[1]["writers"][0])
print("The lead star of the third movie is:", favourite_movies[2]["actors"][0])
print("The main genre of the fourth movie is:", favourite_movies[3]["genres"][0])
 
 
# 5. Calculate average IMDb rating
average_rating = sum(movie["rating"] for movie in favourite_movies) / len(favourite_movies)
 
 
# 6. Calculate average age of the movies
from datetime import date
current_year = date.today().year
average_age = sum(current_year - movie["year"] for movie in favourite_movies) / len(favourite_movies)
 
print(f"Average IMDb rating: {average_rating:.2f}")
print(f"Average age of the movies: {average_age:.1f}")
 
# 7. Print the extended data about every movie
print("\n--- Full details of all movies ---")
for index, movie in enumerate(favourite_movies, start=1):
    print(f"\nMovie {index}: {movie['title']} ({movie['year']})")
    print(f"  IMDb rating: {movie['rating']}")
    print(f"  Description: {movie['description']}")
    print(f"  Directors: {', '.join(movie['directors'])}")
    print(f"  Writers: {', '.join(movie['writers'])}")
    print(f"  Actors: {', '.join(movie['actors'])}")
    print(f"  Genres: {', '.join(movie['genres'])}")
