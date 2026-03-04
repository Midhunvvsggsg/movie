#!/bin/bash

echo "Starting CineTicket servers..."

# Install dependencies if not present
echo "Ensuring dependencies are installed..."
pip install --break-system-packages django djangorestframework django-cors-headers > /dev/null 2>&1

# Apply migrations and create dummy data
python3 manage.py makemigrations
python3 manage.py migrate
python3 setup_dummy_data.py

# Start Django backend in the background
echo "Starting Django backend on port 8000..."
python3 manage.py runserver 0.0.0.0:8000 &
BACKEND_PID=$!

# Start Python HTTP server for the frontend
echo "Starting Frontend server on port 3000..."
cd frontend
python3 -m http.server 3000 &
FRONTEND_PID=$!

echo "=================================================="
echo "Backend running at: http://127.0.0.1:8000/api/"
echo "Frontend running at: http://127.0.0.1:3000/"
echo "Press Ctrl+C to stop both servers."
echo "=================================================="

# Wait for user input to stop
trap "echo 'Stopping servers...'; kill $BACKEND_PID $FRONTEND_PID; exit" SIGINT SIGTERM
wait
