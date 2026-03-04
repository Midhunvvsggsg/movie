from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'movies', views.MovieViewSet)
router.register(r'theaters', views.TheaterViewSet)
router.register(r'showtimes', views.ShowtimeViewSet)

urlpatterns = [
    path('auth/signup/', views.signup_view, name='signup'),
    path('auth/login/', views.login_view, name='login'),
    path('auth/logout/', views.logout_view, name='logout'),
    path('auth/profile/', views.user_profile, name='profile'),
    
    path('', include(router.urls)),
    
    path('showtimes/<int:showtime_id>/seats/', views.showtime_seats_availability, name='showtime_seats'),
    path('bookings/', views.booking_list_create, name='bookings'),
]
