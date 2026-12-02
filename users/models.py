from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = 'STUDENT', 'Студент'
        TEACHER = 'TEACHER', 'Преподаватель'
        DEAN = 'DEAN', 'Завуч'
        PARENT = 'PARENT', 'Родитель'
    role = models.CharField(
        max_length=50,
        choices=Role.choices,
        default=Role.STUDENT,  # <-- Исправлено здесь
        verbose_name='Роль',
    )