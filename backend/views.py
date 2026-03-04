from rest_framework import viewsets, status, generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Movie, Theater, Screen, Showtime, Booking, Seat, BookingSeat
from .serializers import (UserSerializer, MovieSerializer, TheaterSerializer, 
                          ShowtimeSerializer, BookingSerializer, SeatSerializer)

@api_view(['POST'])
@permission_classes([AllowAny])
def signup_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    email = request.data.get('email', '')
    first_name = request.data.get('first_name', '')
    last_name = request.data.get('last_name', '')

    if not username or not password:
        return Response({'error': 'Username and password required'}, status=status.HTTP_400_BAD_REQUEST)

    if User.objects.filter(username=username).exists():
        return Response({'error': 'Username already exists'}, status=status.HTTP_400_BAD_REQUEST)

    user = User.objects.create_user(username=username, password=password, email=email, first_name=first_name, last_name=last_name)
    user.save()
    login(request, user)
    return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)

@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(username=username, password=password)
    if user is not None:
        login(request, user)
        return Response(UserSerializer(user).data)
    return Response({'error': 'Invalid Credentials'}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def logout_view(request):
    logout(request)
    return Response({'message': 'Logged out successfully'})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_profile(request):
    return Response(UserSerializer(request.user).data)

class MovieViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        queryset = Movie.objects.all()
        now_showing = self.request.query_params.get('now_showing', None)
        coming_soon = self.request.query_params.get('coming_soon', None)
        if now_showing is not None:
            queryset = queryset.filter(is_now_showing=now_showing.lower() == 'true')
        if coming_soon is not None:
            queryset = queryset.filter(is_coming_soon=coming_soon.lower() == 'true')
        return queryset

class TheaterViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Theater.objects.all()
    serializer_class = TheaterSerializer
    permission_classes = [AllowAny]

class ShowtimeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Showtime.objects.all()
    serializer_class = ShowtimeSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        queryset = Showtime.objects.all()
        movie_id = self.request.query_params.get('movie_id', None)
        if movie_id is not None:
            queryset = queryset.filter(movie_id=movie_id)
        return queryset

@api_view(['GET'])
@permission_classes([AllowAny])
def showtime_seats_availability(request, showtime_id):
    try:
        showtime = Showtime.objects.get(id=showtime_id)
    except Showtime.DoesNotExist:
        return Response({'error': 'Showtime not found'}, status=status.HTTP_404_NOT_FOUND)
    
    all_seats = Seat.objects.filter(screen=showtime.screen)
    booked_seats = Seat.objects.filter(bookingseat__booking__showtime=showtime)
    
    available_seats = []
    for seat in all_seats:
        available_seats.append({
            'id': seat.id,
            'row': seat.row,
            'number': seat.number,
            'is_booked': seat in booked_seats
        })
        
    return Response({'showtime_id': showtime.id, 'seats': available_seats})

@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def booking_list_create(request):
    if request.method == 'GET':
        # Fallback to fetch all bookings if not authenticated
        if request.user.is_authenticated:
            bookings = Booking.objects.filter(user=request.user).order_by('-booking_time')
        else:
            bookings = Booking.objects.all().order_by('-booking_time')
        return Response(BookingSerializer(bookings, many=True).data)
    
    elif request.method == 'POST':
        showtime_id = request.data.get('showtime_id')
        seat_ids = request.data.get('seat_ids', [])
        user_id = request.data.get('user_id')
        
        user = request.user if request.user.is_authenticated else User.objects.filter(id=user_id).first()
        if not user:
             return Response({'error': 'Authentication required or invalid user_id'}, status=status.HTTP_401_UNAUTHORIZED)
        
        if not showtime_id or not seat_ids:
            return Response({'error': 'showtime_id and seat_ids required'}, status=status.HTTP_400_BAD_REQUEST)
            
        try:
            showtime = Showtime.objects.get(id=showtime_id)
        except Showtime.DoesNotExist:
            return Response({'error': 'Showtime not found'}, status=status.HTTP_404_NOT_FOUND)
            
        seats = Seat.objects.filter(id__in=seat_ids, screen=showtime.screen)
        if len(seats) != len(seat_ids):
            return Response({'error': 'Invalid seat(s) selected for this screen'}, status=status.HTTP_400_BAD_REQUEST)
            
        # Check double booking
        already_booked = BookingSeat.objects.filter(booking__showtime=showtime, seat__in=seats)
        if already_booked.exists():
            return Response({'error': 'One or more selected seats are already booked'}, status=status.HTTP_400_BAD_REQUEST)
            
        total_amount_cents = showtime.price_cents * len(seats)
        
        booking = Booking.objects.create(
            user=user,
            showtime=showtime,
            total_amount_cents=total_amount_cents
        )
        
        for seat in seats:
            BookingSeat.objects.create(booking=booking, seat=seat)
            
        return Response(BookingSerializer(booking).data, status=status.HTTP_201_CREATED)
