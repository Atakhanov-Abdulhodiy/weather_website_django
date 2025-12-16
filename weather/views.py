from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.contrib.auth.models import User
from .models import WeatherHistory
from .utils import get_weather_data, get_forecast_data
from django.contrib import messages
from django.conf import settings


@login_required(login_url="login")
def weather_search_view(request):
    """Main weather search page"""
    return render(request, 'weather.html')


def weather_detail_view(request, city):
    """Get weather details for a specific city"""

    # Query parameters
    unit = request.GET.get('unit', 'metric')
    lang = request.GET.get('lang', 'en')
    simple = request.GET.get('simple', 'false').lower() == 'true'
    include_wind = request.GET.get('include_wind', 'true').lower() == 'true'

    # Fetch weather data
    weather_data = get_weather_data(city, unit, lang)

    if not weather_data.get('success'):
        messages.error(request, weather_data.get('error', 'Unknown error'))
        return render(request, 'weather.html', {'error': weather_data.get('error')})

    try:
        WeatherHistory.objects.create(
            user=request.user,
            city=weather_data['city'],
            temperature=weather_data['temperature'],
            humidity=weather_data.get('humidity'),
            wind_speed=weather_data.get('wind_speed'),
            description=weather_data.get('description'),
        )
    except Exception as e:
        print(f"Error saving to history: {e}")

    context = {
        'weather': weather_data,
        'unit': unit,
        'unit_symbol': '°F' if unit == 'imperial' else '°C',
        'simple': simple,
        'include_wind': include_wind,
        'searched_city': city,
    }

    return render(request, 'weather.html', context)


@login_required(login_url="login")
def forecast_view(request, city):
    """Get 5-day weather forecast"""
    unit = request.GET.get('unit', 'metric')
    lang = request.GET.get('lang', 'en')

    forecast_data = get_forecast_data(city, unit, lang)

    if not forecast_data.get('success'):
        messages.error(request, forecast_data.get('error', 'Unknown error'))
        return render(request, 'forecast.html', {'error': forecast_data.get('error')})

    context = {
        'forecast': forecast_data,
        'unit': unit,
        'unit_symbol': '°F' if unit == 'imperial' else '°C',
        'city': city,
    }

    return render(request, 'forecast.html', context)


@login_required(login_url="login")
def compare_view(request, city1, city2):
    """Compare weather between two cities"""

    unit = request.GET.get('unit', 'metric')
    lang = request.GET.get('lang', 'en')

    weather1 = get_weather_data(city1, unit, lang)
    weather2 = get_weather_data(city2, unit, lang)

    if not weather1.get('success') or not weather2.get('success'):
        error_msg = weather1.get('error') or weather2.get('error') or "Unable to fetch weather data"
        messages.error(request, error_msg)
        return render(request, 'compare.html', {'error': error_msg})

    # ✅ SAVE BOTH CITIES TO HISTORY
    try:
        WeatherHistory.objects.bulk_create([
            WeatherHistory(
                user=request.user,                    # ✅ TO‘G‘RI
                city=weather1['city'],
                temperature=weather1['temperature'],
            ),
            WeatherHistory(
                user=request.user,                    # ✅ TO‘G‘RI
                city=weather2['city'],
                temperature=weather2['temperature'],
            )
        ])
    except Exception as e:
        print(f"Error saving compare history: {e}")

    context = {
        'weather1': weather1,
        'weather2': weather2,
        'unit': unit,
        'unit_symbol': '°F' if unit == 'imperial' else '°C',
        'city1': city1,
        'city2': city2,
    }

    return render(request, 'compare.html', context)


@login_required(login_url="login")
def history_view(request):
    """Display user's weather search history"""
    try:
        user = request.user
        history = WeatherHistory.objects.filter(user=user)[:50]

        context = {
            'history': history,
            'total_searches': history.count(),
        }

        return render(request, 'history.html', context)
    except User.DoesNotExist:
        messages.error(request, 'User not found')
        return render(request, 'history.html', {'history': []})


def docs_view(request):
    """API documentation page"""
    return render(request, 'docs.html')

