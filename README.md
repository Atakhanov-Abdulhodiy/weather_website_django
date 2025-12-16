# Weather Authentication API

Django-based weather application with JWT authentication and OpenWeatherMap integration.

## Features

- ✅ User Registration & Login
- ✅ JWT Token Authentication
- ✅ Current Weather Data
- ✅ 5-Day Weather Forecast
- ✅ Compare Two Cities
- ✅ Weather Search History
- ✅ Query Filters (unit, lang, simple view)
- ✅ Token Blacklist on Logout
- ✅ Responsive Design

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Update `config/settings.py` with your OpenWeatherMap API key:
   ```python
   OPENWEATHER_API_KEY = 'your_api_key_here'
   ```

4. Run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. Create superuser:
   ```bash
   python manage.py createsuperuser
   ```

6. Run server:
   ```bash
   python manage.py runserver
   ```

## API Endpoints

### Authentication
- `POST /signup/` - User registration
- `POST /login/` - User login
- `GET /logout/` - User logout
- `POST /api/auth/refresh/` - Refresh access token

### Weather
- `GET /weather/` - Weather search page
- `GET /weather/city/<city>/` - Get weather for city
- `GET /weather/forecast/<city>/` - Get 5-day forecast
- `GET /weather/compare/<city1>/<city2>/` - Compare two cities
- `GET /weather/history/` - User search history
- `GET /weather/docs/` - API documentation

## Query Parameters

- `unit` - Temperature unit (metric/imperial)
- `lang` - Language (en/ru/uz)
- `simple` - Simple view (true/false)
- `include_wind` - Include wind data (true/false)

## Technologies

- Django 4.2
- JWT Authentication
- OpenWeatherMap API
- SQLite Database
- HTML/CSS/JavaScript

## License

MIT License