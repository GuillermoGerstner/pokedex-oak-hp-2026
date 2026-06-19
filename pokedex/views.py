from django.shortcuts import render

# Create your views here.
from django.http import HttpRequest, HttpResponse
from pokedex.models import Pokemon

def dashboard_pokedex(request: HttpRequest) -> HttpResponse:
    """
    Vista principal que maneja el dashboard y aplica los filtros 
    requeridos por el Profesor Oak según los parámetros de la URL.
    """
    # 1. Traemos TODOS los Pokémon de nuestra base de datos por defecto
    pokemons = Pokemon.objects.all().order_by('poke_id')
    
    # 2. Capturamos si el usuario hizo clic en algún filtro (parámetro 'filtrar_por')
    filtro = request.GET.get('filtrar_por', '')
    
    # 3. Aplicamos la lógica de los filtros de Oak
    if filtro == 'peso':
        # Filtro 1: Pesan más de 30 y menos de 80
        pokemons = pokemons.filter(peso__gt=30, peso__lt=80)
        
    elif filtro == 'grass':
        # Filtro 2: Tipo "grass". Usamos icontains porque un pokémon puede ser "grass, poison"
        pokemons = pokemons.filter(tipos__icontains='grass')
        
    elif filtro == 'combined':
        # Filtro 3: Tipo "flying" y altura mayor a 10
        pokemons = pokemons.filter(tipos__icontains='flying', altura__gt=10)

    # Creamos un "contexto" (un diccionario) para pasarle los datos al archivo HTML
    contexto = {
        'pokemons': pokemons,
        'filtro_actual': filtro
    }
    
    # Renderizamos la página enviándole los datos
    return render(request, 'pokedex/dashboard.html', contexto)