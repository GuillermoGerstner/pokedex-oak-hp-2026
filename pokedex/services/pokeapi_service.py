import requests
from django.db import transaction
from pokedex.models import Pokemon

def sincronizar_pokedex_cron() -> str:
    """
    Se conecta a la Pokeapi, descarga los primeros 50 Pokémon,
    invierte sus nombres y los guarda en la base de datos.
    """
    url_base = "https://pokeapi.co/api/v2/pokemon/"
    pokemons_guardados = 0

    # Usamos una transacción para que, si algo falla a mitad de camino,
    # no nos quede la base de datos incompleta (Rigor y manejo de errores).
    with transaction.atomic():
        for i in range(1, 51):  # Range del 1 al 51 va del 1 al 50 en Python
            try:
                # 1. Hacer la llamada a la API
                respuesta = requests.get(f"{url_base}{i}", timeout=10)
                
                # Si la API responde bien (Código 200)
                if respuesta.status_code == 200:
                    datos = respuesta.json()
                    
                    # 2. Extraer la información que nos pide Oak
                    nombre_real: str = datos["name"]
                    # Transformación: Invertir el nombre usando "slicing" de Python [::-1]
                    nombre_invertido_api: str = nombre_real[::-1]
                    
                    # Extraer el HP (está dentro de una lista llamada 'stats')
                    hp_api: int = 0
                    for stat in datos["stats"]:
                        if stat["stat"]["name"] == "hp":
                            hp_api = stat["base_stat"]
                            break
                    
                    # Extraer los tipos y unirlos por comas (ej: "grass, poison")
                    lista_tipos = [t["type"]["name"] for t in datos["types"]]
                    tipos_api: str = ", ".join(lista_tipos)
                    
                    # Extraer altura y peso
                    altura_api: int = datos["height"]
                    peso_api: int = datos["weight"]

                    # 3. Guardar o actualizar en nuestra Base de Datos (Persistencia)
                    # update_or_create evita que se dupliquen si corremos el script dos veces
                    Pokemon.objects.update_or_create(
                        poke_id=i,
                        defaults={
                            "nombre": nombre_real,
                            "tipos": tipos_api,
                            "hp": hp_api,
                            "altura": altura_api,
                            "peso": peso_api,
                            "nombre_invertido": nombre_invertido_api
                        }
                    )
                    pokemons_guardados += 1
                    
            except requests.RequestException as e:
                # Si hay un error de internet, lo atrapamos para que el programa no se rompa
                print(f"Error de conexión al buscar el Pokémon {i}: {e}")
                continue

    return f"Sincronización exitosa. Se guardaron {pokemons_guardados} Pokémon."