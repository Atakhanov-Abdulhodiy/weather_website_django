from django.contrib import admin
from .models import WeatherHistory

@admin.register(WeatherHistory)
class WeatherHistoryAdmin(admin.ModelAdmin):
    list_display = ['user', 'city', 'temperature', 'humidity', 'timestamp']
    list_filter = ['timestamp', 'city']
    search_fields = ['user__username', 'city']
    readonly_fields = ['timestamp']
    date_hierarchy = 'timestamp'

