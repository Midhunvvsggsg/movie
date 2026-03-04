const API_BASE_URL = 'http://127.0.0.1:8000/api';

const api = {
    getHeaders: () => {
        const token = localStorage.getItem('token');
        const headers = {
            'Content-Type': 'application/json',
        };
        // Simple authentication placeholder for later
        return headers;
    },

    // Movies
    getMovies: async (params = {}) => {
        const queryParams = new URLSearchParams(params).toString();
        const response = await fetch(`${API_BASE_URL}/movies/?${queryParams}`, { credentials: 'omit' });
        if (!response.ok) throw new Error('Failed to fetch movies');
        return response.json();
    },

    getMovie: async (id) => {
        const response = await fetch(`${API_BASE_URL}/movies/${id}/`, { credentials: 'omit' });
        if (!response.ok) throw new Error('Failed to fetch movie details');
        return response.json();
    },

    // Showtimes
    getShowtimes: async (movieId) => {
        const response = await fetch(`${API_BASE_URL}/showtimes/?movie_id=${movieId}`, { credentials: 'omit' });
        if (!response.ok) throw new Error('Failed to fetch showtimes');
        return response.json();
    },

    // Seats
    getSeats: async (showtimeId) => {
        const response = await fetch(`${API_BASE_URL}/showtimes/${showtimeId}/seats/`, { credentials: 'omit' });
        if (!response.ok) throw new Error('Failed to fetch seats');
        return response.json();
    },

    // Auth
    login: async (username, password) => {
        const response = await fetch(`${API_BASE_URL}/auth/login/`, {
            method: 'POST',
            credentials: 'omit',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, password })
        });
        if (!response.ok) {
            const err = await response.json();
            throw new Error(err.error || 'Login failed');
        }
        return response.json();
    },

    // Bookings
    createBooking: async (showtimeId, seatIds) => {
        const userId = JSON.parse(localStorage.getItem('user')).id;
        const response = await fetch(`${API_BASE_URL}/bookings/`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer demo` },
            // Pass user id in body as a workaround if session auth not working over static files
            body: JSON.stringify({ showtime_id: showtimeId, seat_ids: seatIds, user_id: userId })
        });
        if (!response.ok) {
            const err = await response.json();
            throw new Error(err.error || 'Booking failed');
        }
        return response.json();
    }
};

window.api = api;
