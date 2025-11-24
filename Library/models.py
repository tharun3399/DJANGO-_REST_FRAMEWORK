from django.db import models

class Book(models.Model):

    title=models.CharField(max_length=200)
    author=models.CharField(max_length=100)

class LaptopView(models.Model):

    brand=models.CharField(max_length=100)
    model=models.CharField(max_length=100)
    price=models.FloatField()

# Create your models here.
