from django.db import models
from django.contrib.auth.models import User

class Movie(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    trailer_url = models.URLField()
    poster_url = models.URLField(blank=True, null=True)
    rating = models.DecimalField(max_digits=3, decimal_places=1)
    genre = models.CharField(max_length=100)
    language = models.CharField(max_length=50)
    duration_minutes = models.IntegerField()
    cast = models.TextField(help_text="Comma separated list of cast members")
    release_date = models.DateField()
    is_now_showing = models.BooleanField(default=True)
    is_coming_soon = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Theater(models.Model):
    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    city = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} - {self.city}"

class Screen(models.Model):
    theater = models.ForeignKey(Theater, on_delete=models.CASCADE, related_name='screens')
    name = models.CharField(max_length=50)
    total_seats = models.IntegerField()

    def __str__(self):
        return f"{self.name} - {self.theater.name}"

class Showtime(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='showtimes')
    screen = models.ForeignKey(Screen, on_delete=models.CASCADE, related_name='showtimes')
    date = models.DateField()
    time = models.TimeField()
    price_cents = models.IntegerField(help_text="Price in cents")

    def __str__(self):
        return f"{self.movie.title} - {self.screen} - {self.date} {self.time}"

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    showtime = models.ForeignKey(Showtime, on_delete=models.CASCADE)
    booking_time = models.DateTimeField(auto_now_add=True)
    total_amount_cents = models.IntegerField()
    
    def __str__(self):
        return f"Booking {self.id} by {self.user.username}"

class Seat(models.Model):
    screen = models.ForeignKey(Screen, on_delete=models.CASCADE)
    row = models.CharField(max_length=2)
    number = models.IntegerField()
    
    class Meta:
        unique_together = ('screen', 'row', 'number')

    def __str__(self):
        return f"{self.row}{self.number}"

class BookingSeat(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='seats')
    seat = models.ForeignKey(Seat, on_delete=models.CASCADE)
    
    class Meta:
        unique_together = ('booking', 'seat')

    def __str__(self):
        return f"{self.booking.id} - {self.seat}" 
