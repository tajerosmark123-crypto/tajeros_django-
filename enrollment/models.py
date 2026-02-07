from django.db import models

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return f"Prof. {self.name}"

class Course(models.Model):
    title = models.CharField(max_length=100)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.title} ({self.teacher.name})"

class Student(models.Model):
    # Defining the Program choices
    PROGRAM_CHOICES = [
        ('BSIT', 'BS in Information Technology'),
        ('BSCS', 'BS in Computer Science'),
        ('BSCE', 'BS in Civil Engineering'),
        ('BSME', 'BS in Mechanical Engineering'),
        ('BSEE', 'BS in Electrical Engineering'),
    ]

    name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=20, unique=True, verbose_name="ID Number")
    program = models.CharField(max_length=10, choices=PROGRAM_CHOICES, default='BSIT')
    courses = models.ManyToManyField(Course, verbose_name="Subjects to Enroll")

    def __str__(self):
        return f"{self.name} ({self.student_id})"