from django.db import models
from users.models import CustomUser


# Create your models here.
class Group(models.Model):
    name = models.CharField(max_length=100)
    subjects = models.ManyToManyField('Subject', related_name='groups', blank=True)

    def __str__(self):
        return self.name


class Student(models.Model):
    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        primary_key=True,
        limit_choices_to={'role': CustomUser.Role.STUDENT},
    )
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name='students')

    def __str__(self):
        return f'{self.user.last_name} {self.user.first_name}'


class Teacher(models.Model):
    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        primary_key=True,
        limit_choices_to={'role': CustomUser.Role.TEACHER},
    )
    born_date = models.DateField(blank=True, null=True)

    def __str__(self):
        full_name = f'{self.user.last_name} {self.user.first_name}'.strip()
        return full_name or self.user.username


class Subject(models.Model):
    title = models.CharField(max_length=150)
    teachers = models.ManyToManyField(Teacher, related_name='subjects')

    def __str__(self):
        return self.title


class Grade(models.Model):
    # Числовое поле для хранения целых чисел (оценок от 1 до 12)
    value = models.PositiveSmallIntegerField()

    # Поле для хранения даты
    date = models.DateField(auto_now_add=True)

    # Связь со студентом (каждая оценка принадлежит одному студенту)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='grades')

    # Связь с предметом (оценка ставится по конкретному предмету)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='grades')

    def __str__(self):
        return f"{self.student} - {self.subject}: {self.value} ({self.date})"


class Attendance(models.Model):
    # Поле для даты занятия
    date = models.DateField()

    # Логическое поле (Да/Нет) - присутствовал ли студент
    present = models.BooleanField()

    # Связь со студентом
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendances')

    # Связь с предметом
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='attendances')

    def __str__(self):
        status = "Присутствовал(а)" if self.present else "Отсутствовал(а)"
        return f"{self.student} - {self.subject}: {status} ({self.date})"


class Parent(models.Model):
    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        primary_key=True,
        limit_choices_to={'role': CustomUser.Role.PARENT},
    )
    children = models.ManyToManyField(Student, related_name='parents', blank=True)

    def __str__(self):
        full_name = f'{self.user.last_name} {self.user.first_name}'.strip()
        return full_name or self.user.username