from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models
import uuid
from academics.models import ClassGroup

class UserManager(BaseUserManager):
    def create_user(self, email=None, password=None, **extra_fields):
        if not email:
            raise ValueError("Users must have an email address")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("role", "admin")  # default superuser role

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        return self.create_user(email, password, **extra_fields)


class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('teacher', 'Teacher'),
        ('student', 'Student'),
    )

    DEPARTMENT_CHOICES = (
        ('administration', 'Administration'),
        ('teaching', 'Teaching Staff'),
        ('javascript', 'JavaScript'),
        ('python', 'Python'),
        ('kotlin', 'Kotlin'),
        ('html', 'HTML'),
    )

    CLASSGROUP_CHOICES = (
        ('year1', 'Year 1'),
        ('year2', 'Year 2'),
        ('year3', 'Year 3'),
        ('year4', 'Year 4'),
    )

    username = None  # disable default username
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    staff_id = models.CharField(max_length=20, blank=True, null=True, unique=True)
    registration_number = models.CharField(max_length=20, blank=True, null=True, unique=True)
    department = models.CharField(max_length=100, choices=DEPARTMENT_CHOICES)

    # class_group = models.CharField(
    #     # ClassGroup,
    #     # on_delete=models.SET_NULL,
    #     max_length=20,
    #     choices=CLASSGROUP_CHOICES,
    #     blank=True,
    #     null=True,
    #     help_text="Required if role is student"
    # )

    class_group = models.ForeignKey(
        ClassGroup,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        help_text="Required if role is student"
    )

    USERNAME_FIELD = "email"  # Login with email
    REQUIRED_FIELDS = []

    objects = UserManager()  # ✅ use our custom manager

    def save(self, *args, **kwargs):
        if not self.staff_id and self.role in ["admin", "teacher"]:
            self.staff_id = f"SID-{uuid.uuid4().hex[:6].upper()}"
        if not self.registration_number and self.role == "student":
            self.registration_number = f"REG-{uuid.uuid4().hex[:6].upper()}"
        # Ensure students must have a class_group
        if self.role == "student" and not self.class_group:
            raise ValueError("Students must belong to a class group.")    
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.email} ({self.role})"


# profile

from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _

class Profile(models.Model):
    GENDER_CHOICES = (
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    )

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    age = models.PositiveIntegerField(null=True, blank=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True, null=True)
    dob = models.DateField(null=True, blank=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)

    # Student-only fields
    parent_name = models.CharField(max_length=100, blank=True, null=True)
    parent_phone = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} Profile"
    

# Activity - Admin

class Activity(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True)
    action = models.CharField(max_length=255)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username if self.user else 'System'} - {self.action}"
