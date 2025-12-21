from faker import Faker
import random
import json

fake = Faker()

# Define some realistic genres
genres = ["Classic", "Fantasy", "Science Fiction", "Dystopian", "Thriller", 
          "Romance", "Historical Fiction", "Adventure", "Mystery", "Horror"]

books = []

for _ in range(1000):  # generate 1000 books
    memeber = {
        "title": fake.sentence(nb_words=random.randint(2, 6)).rstrip('.'),
        "author": fake.name(),
        "year": random.randint(1800, 2025),
        "genre": random.choice(genres),
        "isbn": fake.isbn13(separator="-")
    }
    books.append(memeber)

# Optional: save to a JSON file
with open("dumy.json", "w") as f:
    json.dump(books, f, indent=4)

print("Generated 1000 fake books and saved to 'fake_books.json'.")

