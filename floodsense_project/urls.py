"""
URL configuration for floodsense_project project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Include URLs from our app
    path('', include('floodsense_app.urls')),
    # Include Django's built-in authentication URLs (for login, logout)
    path('accounts/', include('django.contrib.auth.urls')),
]

