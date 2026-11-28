from django.db import models


class Student(models.Model):

    student_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    birth_date = models.DateField()
    address = models.TextField()

    email = models.EmailField()
    contact_number = models.CharField(max_length=20)

    previous_school = models.CharField(max_length=200)
    previous_grade_level = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"