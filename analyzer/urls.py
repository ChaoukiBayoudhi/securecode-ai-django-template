from django.urls import path
from analyzer import views

urlpatterns = [
    path("health/", views.health, name="health"),
    path("analyze/", views.analyze_code, name="analyze_code"),
]
