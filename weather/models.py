from django.db import models
from django.contrib.auth.models import User

class WeatherHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='weather_searches')
    city = models.CharField(max_length=100)
    temperature = models.FloatField()
    humidity = models.IntegerField(null=True, blank=True)
    wind_speed = models.FloatField(null=True, blank=True)
    description = models.CharField(max_length=200, null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']
        verbose_name_plural = 'Weather Histories'

    def __str__(self):
        return f"{self.user.username} - {self.city} - {self.timestamp.strftime('%Y-%m-%d %H:%M')}"

    def get_temperature_display(self):
        """Return temperature with unit"""
        return f"{self.temperature}°C"

