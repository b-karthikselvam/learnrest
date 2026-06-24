from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=50)
    item_purchased = models.CharField(max_length=50)
    
