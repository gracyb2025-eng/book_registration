from django.db import models

# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=20)
    author = models.CharField(max_length=25)
    published_date = models.DateField(null=True, blank=True)
    isbn = models.CharField(max_length=15)
    summary = models.TextField(null=True, blank=True)
