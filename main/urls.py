from django.urls import path
from . import views

# Pola URL untuk aplikasi 'calculator'
urlpatterns = [
    # Akses kalkulator IPK di path utama '/' dari aplikasi ini (misalnya: /gpa/)
    path('', views.gpa_calculator_view, name='gpa_calculator'),
]