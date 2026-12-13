from django.core.validators import MinLengthValidator
from django.db import models


class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    password = models.CharField(
        max_length=16,
        validators=[MinLengthValidator(8)],
        null=False,
    )

    def __str__(self):
        return self.name