import os
import django
import datetime

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'movie_booking.settings')
django.setup()

from backend.models import Movie, Theater, Screen, Showtime, Seat

def create_dummy_data():
    print("Creating dummy data...")
    
    # Create movies
    movie1 = Movie.objects.create(
        title="Dune: Part Two",
        description="Paul Atreides unites with Chani and the Fremen while on a warpath of revenge against the conspirators who destroyed his family.",
        trailer_url="https://www.youtube.com/watch?v=Way9Dexny3w",
        poster_url="https://image.tmdb.org/t/p/original/1pdfLvkbY9ohJlCjQH2JGjjcNsV.jpg",
        rating=8.8,
        genre="Action, Sci-Fi",
        language="English",
        duration_minutes=166,
        cast="Timothée Chalamet, Zendaya, Rebecca Ferguson",
        release_date=datetime.date(2024, 3, 1),
        is_now_showing=True
    )

    movie2 = Movie.objects.create(
        title="The Batman",
        description="When the Riddler, a sadistic serial killer, begins murdering key political figures in Gotham, Batman is forced to investigate the city's hidden corruption and question his family's involvement.",
        trailer_url="https://www.youtube.com/watch?v=mqqft2x_Aa4",
        poster_url="https://image.tmdb.org/t/p/original/74xTEgt7R36Fpooo50r9T25onhq.jpg",
        rating=7.9,
        genre="Action, Crime, Drama",
        language="English",
        duration_minutes=176,
        cast="Robert Pattinson, Zoë Kravitz, Paul Dano",
        release_date=datetime.date(2022, 3, 4),
        is_now_showing=True
    )

    # Create theater
    theater = Theater.objects.create(
        name="AMC Empire 25",
        location="234 West 42nd Street",
        city="New York"
    )

    # Create screens
    screen1 = Screen.objects.create(
        theater=theater,
        name="Screen 1 (IMAX)",
        total_seats=60
    )
    screen2 = Screen.objects.create(
        theater=theater,
        name="Screen 2",
        total_seats=40
    )

    # Create seats for Screen 1
    rows = ['A', 'B', 'C', 'D', 'E', 'F']
    for row in rows:
        for num in range(1, 11):
            Seat.objects.create(screen=screen1, row=row, number=num)

    # Create seats for Screen 2
    rows_s2 = ['A', 'B', 'C', 'D']
    for row in rows_s2:
        for num in range(1, 11):
            Seat.objects.create(screen=screen2, row=row, number=num)

    # Create showtimes
    Showtime.objects.create(
        movie=movie1,
        screen=screen1,
        date=datetime.date.today(),
        time=datetime.time(18, 30),
        price_cents=1800
    )
    Showtime.objects.create(
        movie=movie1,
        screen=screen1,
        date=datetime.date.today(),
        time=datetime.time(21, 45),
        price_cents=1800
    )
    Showtime.objects.create(
        movie=movie2,
        screen=screen2,
        date=datetime.date.today(),
        time=datetime.time(19, 00),
        price_cents=1500
    )

    print("Dummy data successfully created!")

if __name__ == "__main__":
    if not Movie.objects.exists():
        create_dummy_data()
    else:
        print("Data already exists. Skipping.")
