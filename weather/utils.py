import requests
from django.conf import settings
from datetime import datetime


def get_weather_data(city, unit='metric', lang='en'):
    """
    Fetch current weather data from OpenWeatherMap API

    Args:
        city: City name
        unit: 'metric' (Celsius) or 'imperial' (Fahrenheit)
        lang: Language code (en, ru, uz, etc.)

    Returns:
        dict: Weather data or error message
    """
    base_url = "http://api.openweathermap.org/data/2.5/weather"

    params = {
        'q': city,
        'appid': settings.OPENWEATHER_API_KEY,
        'units': unit,
        'lang': lang
    }

    try:
        response = requests.get(base_url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        return {
            'success': True,
            'city': data['name'],
            'country': data['sys']['country'],
            'temperature': round(data['main']['temp'], 1),
            'feels_like': round(data['main']['feels_like'], 1),
            'humidity': data['main']['humidity'],
            'wind_speed': round(data['wind']['speed'], 1),
            'description': data['weather'][0]['description'].capitalize(),
            'icon': data['weather'][0]['icon'],
            'pressure': data['main']['pressure'],
            'temp_min': round(data['main']['temp_min'], 1),
            'temp_max': round(data['main']['temp_max'], 1),
            'clouds': data['clouds']['all'],
            'visibility': data.get('visibility', 0) / 1000,  # Convert to km
            'sunrise': datetime.fromtimestamp(data['sys']['sunrise']).strftime('%H:%M'),
            'sunset': datetime.fromtimestamp(data['sys']['sunset']).strftime('%H:%M'),
        }
    except requests.exceptions.HTTPError as e:
        if response.status_code == 404:
            return {'success': False, 'error': 'City not found'}
        return {'success': False, 'error': f'API Error: {str(e)}'}
    except requests.exceptions.Timeout:
        return {'success': False, 'error': 'Request timeout. Please try again.'}
    except requests.exceptions.RequestException as e:
        return {'success': False, 'error': f'Network error: {str(e)}'}
    except Exception as e:
        return {'success': False, 'error': f'Unexpected error: {str(e)}'}


def get_forecast_data(city, unit='metric', lang='en'):
    """
    Fetch 5-day weather forecast from OpenWeatherMap API

    Args:
        city: City name
        unit: 'metric' or 'imperial'
        lang: Language code

    Returns:
        dict: Forecast data or error message
    """
    base_url = "http://api.openweathermap.org/data/2.5/forecast"

    params = {
        'q': city,
        'appid': settings.OPENWEATHER_API_KEY,
        'units': unit,
        'lang': lang
    }

    try:
        response = requests.get(base_url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        # Process forecast data (get daily forecasts at 12:00)
        forecasts = []
        seen_dates = set()

        for item in data['list']:
            date = item['dt_txt'].split(' ')[0]
            time = item['dt_txt'].split(' ')[1]

            # Get one forecast per day (preferably at 12:00)
            if date not in seen_dates and ('12:00:00' in time or len(seen_dates) < 5):
                forecasts.append({
                    'date': date,
                    'day': datetime.strptime(date, '%Y-%m-%d').strftime('%A'),
                    'temperature': round(item['main']['temp'], 1),
                    'temp_min': round(item['main']['temp_min'], 1),
                    'temp_max': round(item['main']['temp_max'], 1),
                    'humidity': item['main']['humidity'],
                    'wind_speed': round(item['wind']['speed'], 1),
                    'description': item['weather'][0]['description'].capitalize(),
                    'icon': item['weather'][0]['icon'],
                })
                seen_dates.add(date)

            if len(forecasts) >= 5:
                break

        return {
            'success': True,
            'city': data['city']['name'],
            'country': data['city']['country'],
            'forecasts': forecasts
        }
    except requests.exceptions.HTTPError as e:
        if response.status_code == 404:
            return {'success': False, 'error': 'City not found'}
        return {'success': False, 'error': f'API Error: {str(e)}'}
    except requests.exceptions.Timeout:
        return {'success': False, 'error': 'Request timeout. Please try again.'}
    except Exception as e:
        return {'success': False, 'error': f'Error: {str(e)}'}


