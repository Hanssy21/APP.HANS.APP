from django.db import models

class Skater(models.Model):
    nombre = models.CharField(max_length=100)
    edad = models.IntegerField()
    pais = models.CharField(max_length=100)
    estilo = models.CharField(max_length=100)  # Street, Park, Vert, etc.

    def __str__(self):
        return self.nombre


class Truco(models.Model):
    skater = models.ForeignKey(Skater, on_delete=models.CASCADE, related_name="trucos")
    nombre = models.CharField(max_length=100)
    dificultad = models.CharField(max_length=50)  # Fácil, Medio, Difícil, Pro
    tiempo_en_segundos = models.IntegerField(help_text="Tiempo que tarda en hacer el truco")

    def __str__(self):
        return f"{self.nombre} - {self.skater.nombre}"


# Create your models here.
