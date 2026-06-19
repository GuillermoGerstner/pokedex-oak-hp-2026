from django.urls import path
from pokedex.views import dashboard_pokedex

urlpatterns = [
    # Cuando el usuario entre a la raíz de la app, se ejecutará nuestra vista
    path('', dashboard_pokedex, name='dashboard'),
]