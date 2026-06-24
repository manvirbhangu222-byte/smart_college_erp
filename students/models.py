from django.db import models
from django.contrib.auth.models import User

face_image = models.ImageField(upload_to='student_faces/', null=True, blank=True)
class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    roll_no = models.CharField(max_length=20, unique=True)
    course = models.CharField(max_length=100)
    semester = models.IntegerField()
    section = models.CharField(max_length=10)

    def __str__(self):
        return self.user.username


class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    date = models.DateField()
    subject = models.CharField(max_length=100)
    status = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.student} - {self.date} - {self.status}"


class Marks(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    exam = models.CharField(max_length=50)
    marks = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.student} - {self.subject} - {self.exam}"
