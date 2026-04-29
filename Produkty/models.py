from django.db import models


class Kategoria(models.Model):
    nazwa = models.CharField(max_length=30)

    def __str__(self):
        return self.nazwa


class Produkty(models.Model):
    kategoria = models.ForeignKey(Kategoria, on_delete=models.CASCADE)

    nazwa = models.CharField(max_length=100)
    opis = models.TextField(blank=True)
    cena = models.DecimalField(max_digits=12, decimal_places=2)

    obrazek = models.CharField(max_length=120)

    def __str__(self):
        return self.nazwa