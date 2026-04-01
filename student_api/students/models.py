from django.db import models

# Create your models here.
class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    full_name = models.CharField(max_length=100)
    email = models.CharField(unique=True)
    course = models.CharField(max_length=100)
    year_level = models.CharField()

    def __str__(self):
        return self.full_name