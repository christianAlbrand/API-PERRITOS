from django.db import models

class Dog(models.Model):
    nombre = models.CharField(max_length=100)
    raza = models.CharField(max_length=100)
    edad = models.IntegerField()
    tamaño = models.CharField(max_length=20)
    peso = models.FloatField(default=0)
    color = models.CharField(max_length=50, blank=True)
    vacunado = models.BooleanField(default=False)
    adoptado = models.BooleanField(default=False)
    energia = models.CharField(max_length=20, blank=True)
    genero = models.CharField(max_length=10, blank=True)

    def __str__(self):
        return self.nombre