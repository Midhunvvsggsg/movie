from django.contrib import admin
from .models import Movie, Theater, Screen, Showtime, Booking, Seat, BookingSeat

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'release_date', 'rating', 'language', 'is_now_showing', 'is_coming_soon')
    list_filter = ('is_now_showing', 'is_coming_soon', 'language', 'genre')
    search_fields = ('title', 'genre')

@admin.register(Theater)
class TheaterAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'location')
    search_fields = ('name', 'city')

@admin.register(Screen)
class ScreenAdmin(admin.ModelAdmin):
    list_display = ('name', 'theater', 'total_seats')
    list_filter = ('theater',)

@admin.register(Showtime)
class ShowtimeAdmin(admin.ModelAdmin):
    list_display = ('movie', 'screen', 'date', 'time', 'price_cents')
    list_filter = ('date', 'movie', 'screen__theater')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'showtime', 'booking_time', 'total_amount_cents')
    list_filter = ('booking_time', 'showtime__movie')

@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ('screen', 'row', 'number')
    list_filter = ('screen__theater', 'screen')

@admin.register(BookingSeat)
class BookingSeatAdmin(admin.ModelAdmin):
    list_display = ('booking', 'seat')
