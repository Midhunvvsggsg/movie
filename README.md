# CineTicket - Movie Booking Full Stack Web App

This is a full-stack web application designed for booking movie tickets. It's built with a Django/Django REST Framework backend and a vanilla HTML/CSS/JS frontend.

## Prerequisites
- Python 3.8+
- Modern Web Browser

## Setup the Backend
1. **Navigate to the project directory:**
   ```bash
   cd /home/vector/movie
   ```
2. **Install dependencies:**
    Since recent Ubuntu/Debian versions use externally managed environments by default, you can either install the system package or bypass the warning:
   ```bash
   pip install --break-system-packages django djangorestframework django-cors-headers
   ```
   *(Note: Alternatively, if you prefer using a virtual environment, you may need to run `sudo apt install python3-venv` first, then run `python3 -m venv venv`, `source venv/bin/activate`, and then run the `pip install` without the `--break-system-packages` flag).*

3. **Run database migrations:**
   ```bash
   python3 manage.py makemigrations
   python3 manage.py migrate
   ```

4. **Populate dummy data (Movies, Theaters, Seats, Showtimes):**
   ```bash
   python3 setup_dummy_data.py
   ```

5. **Start the Django server:**
   ```bash
   python3 manage.py runserver 0.0.0.0:8000
   ```
   *The backend APIs will now be accessible at http://127.0.0.1:8000/api/*

## Setup the Frontend
1. Open a new terminal window.
2. Navigate to the frontend directory:
   ```bash
   cd /home/vector/movie/frontend
   ```
3. Run a simple HTTP server to serve the frontend files:
   ```bash
   python3 -m http.server 3000
   ```
4. **Open in browser:** Navigate to http://127.0.0.1:3000/ to view the application.

## Features Built
- **Authentication**: Login and Signup flow with session/token handling.
- **Movie Listing**: Cinematic landing page with dynamically fetched recommended movies.
- **Showtime Selection**: Detailed movie page featuring all available showtimes across theaters.
- **Interactive Seat Selection**: A visually engaging theater seat map simulating a cinema hall, with real-time price calculation and double-booking prevention.
- **Booking Confirmation**: Success page showing booking details mapping to the database.

## Technologies Used
- **Backend:** Django 6.0, Django REST Framework, SQLite
- **Frontend:** Vanilla HTML5, CSS3 with standard CSS Variables for dark theme, Vanilla Javascript (ES6) with async/await.
- **Styling:** Custom CSS with a modern dark theme inspired by platforms like Netflix and BookMyShow.
