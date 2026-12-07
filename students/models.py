from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя")
    age = models.IntegerField(verbose_name="Возраст")
    email = models.EmailField(verbose_name="Email")

    def __str__(self):
        return self.name
