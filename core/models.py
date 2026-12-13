from django.db import models
from django.db.models import CharField


# Create your models here.

class Subject(models.Model):
    name = CharField(max_length=100, unique=True)
    description = models.TextField()

    def __str__(self) -> str:
        return self.name