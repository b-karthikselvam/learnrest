from django.db import models

class Family(models.Model):
    relation = models.CharField(max_length=50)
    name = models.CharField(max_length=50)
    age = models.CharField(max_length=10)
