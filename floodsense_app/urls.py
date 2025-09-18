from django.urls import path
from . import views

urlpatterns = [
    # Public home page
    path('', views.home_view, name='home'),
    # User dashboard (requires login)
    path('dashboard/', views.dashboard_view, name='dashboard'),
]

