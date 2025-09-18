from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import MonitoredLocation, Alert, SensorData
import json
from django.utils import timezone
from datetime import timedelta

def home_view(request):
    """Renders the public-facing homepage."""
    return render(request, 'index.html')

@login_required
def dashboard_view(request):
    """
    Renders the user dashboard, passing real-time data to the template.
    Requires the user to be logged in.
    """
    # Fetch all necessary data from the database
    locations = MonitoredLocation.objects.all()
    recent_alerts = Alert.objects.all()[:10] # Get 10 newest alerts

    # Prepare map data (serializing queryset to list of dicts)
    map_locations = list(locations.values('name', 'latitude', 'longitude'))
    # Add risk level to each location for map markers
    for loc in map_locations:
        latest_alert = Alert.objects.filter(location__name=loc['name']).order_by('-timestamp').first()
        loc['risk'] = latest_alert.risk_level if latest_alert else 'LOW'

    # --- Prepare Chart Data (Example for one location) ---
    # In a real app, you might let the user select a location
    chart_data = {}
    first_location = locations.first()
    if first_location:
        # Get data for the last 7 days
        one_week_ago = timezone.now() - timedelta(days=7)
        sensor_data = SensorData.objects.filter(
            location=first_location,
            timestamp__gte=one_week_ago
        ).order_by('timestamp')

        chart_data = {
            'location_name': first_location.name,
            'labels': [d.timestamp.strftime('%a, %b %d') for d in sensor_data],
            'rainfall': [d.rainfall_mm for d in sensor_data],
            'river_level': [d.river_level_m for d in sensor_data],
        }

    context = {
        'username': request.user.username,
        'recent_alerts': recent_alerts,
        'locations': locations,
        # Convert data to JSON strings to be safely embedded in HTML and parsed by JavaScript
        'map_locations_json': json.dumps(map_locations),
        'chart_data_json': json.dumps(chart_data),
    }
    return render(request, 'dashboard.html', context)

