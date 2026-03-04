from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Movie, Theater, Screen, Showtime, Booking, Seat, BookingSeat

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name')

class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'

class TheaterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Theater
        fields = '__all__'

class ScreenSerializer(serializers.ModelSerializer):
    theater = TheaterSerializer(read_only=True)
    class Meta:
        model = Screen
        fields = '__all__'

class ShowtimeSerializer(serializers.ModelSerializer):
    movie = MovieSerializer(read_only=True)
    screen = ScreenSerializer(read_only=True)
    class Meta:
        model = Showtime
        fields = '__all__'

class SeatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Seat
        fields = '__all__'

class BookingSeatSerializer(serializers.ModelSerializer):
    seat = SeatSerializer(read_only=True)
    class Meta:
        model = BookingSeat
        fields = ('id', 'seat')

class BookingSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    showtime = ShowtimeSerializer(read_only=True)
    seats = BookingSeatSerializer(many=True, read_only=True)

    class Meta:
        model = Booking
        fields = ('id', 'user', 'showtime', 'booking_time', 'total_amount_cents', 'seats')
