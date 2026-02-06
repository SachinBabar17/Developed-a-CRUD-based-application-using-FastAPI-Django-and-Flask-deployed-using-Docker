from django.db import models

# Create your models here.
# from django.db import models


class users(models.Model):
    name = models.TextChoices("MedalType", "GOLD SILVER BRONZE")
    email = models.CharField(max_length=60)
    age = models.CharField(blank=True, choices=MedalType, max_length=10)