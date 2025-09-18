from django.contrib import admin
from .models import MonitoredLocation, Alert, SensorData

@admin.register(MonitoredLocation)
class MonitoredLocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'latitude', 'longitude')
    search_fields = ('name',)

@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ('location', 'risk_level', 'timestamp')
    list_filter = ('risk_level', 'location')
    search_fields = ('location__name', 'message')

@admin.register(SensorData)
class SensorDataAdmin(admin.ModelAdmin):
    list_display = ('location', 'timestamp', 'rainfall_mm', 'river_level_m', 'soil_moisture_pct')
    list_filter = ('location',)
    search_fields = ('location__name',)

