from django.urls import path
from . import views

urlpatterns = [
    path("", views.home),
    path("fortune/", views.fortune),
    path("fortune/<str:category>/", views.fortune_by_category),
]
