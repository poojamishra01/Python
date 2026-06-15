"""
 Challenge:  Personal Movie Tracker with JSON

Create a Python CLI tool that lets users maintain their own personal movie database, like a mini IMDb.

Your program should:
1. Store all movie data in a `movies.json` file.
2. Each movie should have:
   - Title
   - Genre
   - Rating (out of 10)
3. Allow the user to:
   - Add a movie
   - View all movies
   - Search movies by title or genre
   - Exit the app

Bonus:
- Prevent duplicate titles from being added
- Format output in a clean table
- Use JSON for reading/writing structured data
"""
import os
import json

FILENAME= "movies.json"
def load_movies():
    if not os.path.exists(FILENAME):
        return []
    else:
        with open(FILENAME,'r',encoding='utf-8') as jsonfile:
            return json.load(jsonfile)
        
def add_movie(movies):
    title = input("Enter movie name: ").strip().lower()
    if any(movie['title'].lower()== title for movie in movies ):
        print("Movie already exist ! ")
        return 
    genre = input("Enter movie genre: ").strip()
    try:
        rating = int(input("Enter movie rating(1-10): ").strip())
        if not (1<= rating <= 10):
            raise ValueError
    except ValueError:
        print("Rating is invalid")
        return
    

    movies.append({"title" : title ,"genre" : genre , "rating": rating})
    save_movie(movies)
    print("Movies added !")

def save_movie(movies):
    if not movies:
        print("No movie to save !!")
    else:
        with open(FILENAME, 'w',encoding='utf-8') as jsonfile:
            json.dump(movies,jsonfile , indent=2)
            print("movie saved succssfully !")

def view_movies(movies):
    if not movies:
        print("No movie to display !")
        return
    print("\n Movies are :")
    print('_'* 80)
    for movie in movies:
        print(f"Movie title: {movie['title']} || Movie Genre: {movie['genre']} || Movie Rating: {movie['rating']}")
    print('_'* 80)
    
def search_movie(movies):
    term = input("Enter the term to search (title or genre): ").strip()
    result = [movie for movie in movies if movie['title'].lower() == term or movie['genre'].lower() == term]
    if len(result) < 1:
        print("\n No movie found !")
        return
    print(f"\n Total movie(s) found: {len(result)}")
    for movie in result:
        print(f"Movie title: {movie['title']} || Movie Genre: {movie['genre']} || Movie Rating: {movie['rating']}")

        
def main():
    movies = load_movies()
    while True:
        print("\nChoices: ")
        print("1 - Add a movie")
        print("2 - view all movies" )
        print("3 - Search movie by title or genre")
        print("4 - Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            add_movie(movies)
        elif choice == '2':
            view_movies(movies)
        elif choice == "3":
            search_movie(movies)
        elif choice == "4":
            break

if __name__ == '__main__':
    main()




