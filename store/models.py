from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    price = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='books/')
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.title

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    price = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='books/')
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.title
