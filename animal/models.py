from django.db import models

# Create your models here.
class Animal(models.Model):
    specius = models.CharField(max_length=50)
    age = models.IntegerField(max_length=10)
    