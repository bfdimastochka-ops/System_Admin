from django.db import models


class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Назва предмета")
    description = models.TextField(blank=True, default="", verbose_name="Опис")

    class Meta:
        verbose_name = "Предмет"
        verbose_name_plural = "Предмети"
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class Teacher(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Ім'я")
    last_name = models.CharField(max_length=100, verbose_name="Прізвище")
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="teachers",
        verbose_name="Предмет",
    )

    class Meta:
        verbose_name = "Вчитель"
        verbose_name_plural = "Вчителі"
        ordering = ["last_name", "first_name"]

    def __str__(self) -> str:
        return f"{self.first_name} {self.last_name} ({self.subject.name})"


class Class(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name="Назва класу")
    year = models.PositiveSmallIntegerField(verbose_name="Рік навчання")

    class Meta:
        verbose_name = "Клас"
        verbose_name_plural = "Класи"
        ordering = ["year", "name"]

    def __str__(self) -> str:
        return self.name


class Student(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Ім'я")
    last_name = models.CharField(max_length=100, verbose_name="Прізвище")
    school_class = models.ForeignKey(
        Class,
        on_delete=models.CASCADE,
        related_name="students",
        verbose_name="Клас",
    )

    class Meta:
        verbose_name = "Учень"
        verbose_name_plural = "Учні"
        ordering = ["last_name", "first_name"]

    def __str__(self) -> str:
        return f"{self.first_name} {self.last_name} ({self.school_class.name})"
