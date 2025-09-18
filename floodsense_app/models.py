from django.db import models
from django.utils import timezone


class MonitoredLocation(models.Model):
	"""Represents a geographical location being monitored for flood risk."""
	name = models.CharField(max_length=100, help_text="e.g., Downtown Ambala")
	latitude = models.FloatField()
	longitude = models.FloatField()

	def __str__(self):
		return self.name


class Alert(models.Model):
	"""Represents a flood alert for a specific location."""
	class RiskLevel(models.TextChoices):
		LOW = 'LOW', 'Low'
		MEDIUM = 'MEDIUM', 'Medium'
		HIGH = 'HIGH', 'High'
		SEVERE = 'SEVERE', 'Severe'

	location = models.ForeignKey(MonitoredLocation, on_delete=models.CASCADE, related_name='alerts')
	risk_level = models.CharField(max_length=10, choices=RiskLevel.choices, default=RiskLevel.LOW)
	message = models.TextField(help_text="Details about the alert.")
	timestamp = models.DateTimeField(default=timezone.now)

	def __str__(self):
		return f"{self.risk_level} risk for {self.location.name} at {self.timestamp.strftime('%Y-%m-%d %H:%M')}"

	class Meta:
		ordering = ['-timestamp'] # Show newest alerts first


class SensorData(models.Model):
	"""Represents time-series data from a sensor at a location."""
	location = models.ForeignKey(MonitoredLocation, on_delete=models.CASCADE, related_name='sensor_data')
	timestamp = models.DateTimeField(default=timezone.now)
	rainfall_mm = models.FloatField(verbose_name="Rainfall (mm)")
	river_level_m = models.FloatField(verbose_name="River Level (m)")
	soil_moisture_pct = models.FloatField(verbose_name="Soil Moisture (%)")

	def __str__(self):
		return f"Data for {self.location.name} at {self.timestamp.strftime('%Y-%m-%d %H:%M')}"

	class Meta:
		ordering = ['timestamp'] # Order data chronologically
