from django.db import models

# Create your models here.
class Pokemon(models.Model):
    # El 'ID' de Django se crea automáticamente, pero como la Pokeapi tiene sus propios IDs (ej: Bulbasaur es el 1),
    # crearemos un campo específico para guardar el ID real del Pokémon.
    poke_id: models.IntegerField = models.IntegerField(unique=True)
    
    # Campos de texto para el nombre y el tipo (un Pokémon puede tener más de un tipo, ej: "grass, poison")
    nombre: models.CharField = models.CharField(max_length=100)
    tipos: models.CharField = models.CharField(max_length=100)
    
    # Campos numéricos para las estadísticas (usamos IntegerField para números enteros)
    hp: models.IntegerField = models.IntegerField()
    altura: models.IntegerField = models.IntegerField()
    peso: models.IntegerField = models.IntegerField()
    
    # Columna especial solicitada por el Profesor Oak para la transformación de datos
    nombre_invertido: models.CharField = models.CharField(max_length=100)

    # Esto sirve para que cuando veamos el Pokémon en el panel de control, nos muestre su nombre real
    def __str__(self) -> str:
        return f"{self.nombre} (ID: {self.poke_id})"