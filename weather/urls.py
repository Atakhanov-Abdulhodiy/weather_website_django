from django.urls import path
from . import views

urlpatterns = [
    path('', views.weather_search_view, name='weather_search'),
    path('weather/', views.weather_search_view, name='weather_search'),
    path('weather/city/<str:city>/', views.weather_detail_view, name='weather_detail'),
    path('weather/forecast/<str:city>/', views.forecast_view, name='weather_forecast'),
    path('weather/compare/<str:city1>/<str:city2>/', views.compare_view, name='weather_compare'),
    path('weather/history/', views.history_view, name='weather_history'),
    path('docs/', views.docs_view, name='api_docs'),
]
