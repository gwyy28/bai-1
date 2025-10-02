from django.db import models


# Create your models here.
class Index(models.Model):
    image = models.TextField()
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name


class Shop(models.Model):
    image = models.TextField()
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name


class About(models.Model):
    image = models.TextField()
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    description = models.TextField(unique=True)

    def __str__(self):
        return self.name
