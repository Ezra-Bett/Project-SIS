from django.db import models
from django.conf import settings

class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class ClassGroup(models.Model):
    year = models.PositiveIntegerField()  # e.g. 1, 2, 3, 4
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    def __str__(self):
        return f"Year {self.year} - {self.department.name}"
    

# Assignments

User = settings.AUTH_USER_MODEL

class Assignment(models.Model):
    teacher = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        limit_choices_to={'role': 'teacher'},
        related_name="assignments_created"
    )
    class_group = models.ForeignKey(
        ClassGroup, 
        on_delete=models.CASCADE, 
        related_name="assignments"
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to="assignments/")
    deadline = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.class_group})"
    

from django.utils import timezone

class Submission(models.Model):
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name="submissions")
    student = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'student'})
    file = models.FileField(upload_to="submissions/")
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_late = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if self.assignment.deadline < timezone.now():
            self.is_late = True
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student.email} - {self.assignment.title}"
