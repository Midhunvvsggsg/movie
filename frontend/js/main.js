document.addEventListener('DOMContentLoaded', () => {
    // Check if user is logged in
    const token = localStorage.getItem('token');
    const userStr = localStorage.getItem('user');
    const authSection = document.getElementById('auth-section');

    if (token && userStr && authSection) {
        const user = JSON.parse(userStr);
        authSection.innerHTML = `
            <span style="color: var(--text-muted); margin-right: 15px;">Hi, ${user.username}</span>
            <button onclick="logout()" class="btn btn-outline" style="border-color: var(--accent-primary); color: var(--accent-primary);">Log Out</button>
        `;
    }

    // Load movies on homepage
    const recommendedMoviesContainer = document.getElementById('recommended-movies');
    if (recommendedMoviesContainer) {
        loadRecommendedMovies();
    }
});

async function loadRecommendedMovies() {
    try {
        const movies = await window.api.getMovies({ now_showing: true });
        const container = document.getElementById('recommended-movies');

        if (!movies || movies.length === 0) {
            container.innerHTML = '<p>No movies available at the moment.</p>';
            return;
        }

        container.innerHTML = ''; // Clear skeleton

        movies.forEach(movie => {
            const card = document.createElement('div');
            card.className = 'movie-card';
            // Click to navigate to movie details
            card.onclick = () => window.location.href = `movie.html?id=${movie.id}`;

            const posterUrl = movie.poster_url || 'https://via.placeholder.com/300x450?text=No+Poster';

            card.innerHTML = `
                <div class="movie-poster-container">
                    <img src="${posterUrl}" alt="${movie.title}" class="movie-poster">
                    <div class="movie-rating-badge">
                        <i class="fas fa-star"></i> ${movie.rating}
                    </div>
                </div>
                <div class="movie-info">
                    <h3 class="movie-title">${movie.title}</h3>
                    <div class="movie-meta">
                        <span>${movie.language}</span>
                        <span>${movie.duration_minutes} min</span>
                    </div>
                    <div class="movie-tags">
                        ${movie.genre.split(',').slice(0, 2).map(g => `<span class="tag">${g.trim()}</span>`).join('')}
                    </div>
                </div>
            `;
            container.appendChild(card);
        });

    } catch (error) {
        console.error('Error loading movies:', error);
        document.getElementById('recommended-movies').innerHTML = '<p>Failed to load movies. Please try again later.</p>';
    }
}

function logout() {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    window.location.reload();
}
