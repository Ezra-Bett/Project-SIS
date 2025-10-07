# # users/models.py:  
# from django.contrib.auth.models import AbstractUser, BaseUserManager
# from django.db import models
# import uuid
# from academics.models import ClassGroup

# class UserManager(BaseUserManager):
#     def create_user(self, email=None, password=None, **extra_fields):
#         if not email:
#             raise ValueError("Users must have an email address")
#         email = self.normalize_email(email)
#         user = self.model(email=email, **extra_fields)
#         user.set_password(password)
#         user.save(using=self._db)
#         return user

#     def create_superuser(self, email, password=None, **extra_fields):
#         extra_fields.setdefault("is_staff", True)
#         extra_fields.setdefault("is_superuser", True)
#         extra_fields.setdefault("role", "admin")  # default superuser role

#         if extra_fields.get("is_staff") is not True:
#             raise ValueError("Superuser must have is_staff=True.")
#         if extra_fields.get("is_superuser") is not True:
#             raise ValueError("Superuser must have is_superuser=True.")

#         return self.create_user(email, password, **extra_fields)


# class User(AbstractUser):
#     ROLE_CHOICES = (
#         ('admin', 'Admin'),
#         ('teacher', 'Teacher'),
#         ('student', 'Student'),
#     )

#     DEPARTMENT_CHOICES = (
#         ('administration', 'Administration'),
#         ('teaching', 'Teaching Staff'),
#         ('javascript', 'JavaScript'),
#         ('python', 'Python'),
#         ('kotlin', 'Kotlin'),
#         ('html', 'HTML'),
#     )

#     CLASSGROUP_CHOICES = (
#         ('year1', 'Year 1'),
#         ('year2', 'Year 2'),
#         ('year3', 'Year 3'),
#         ('year4', 'Year 4'),
#     )

#     username = None  # disable default username
#     email = models.EmailField(unique=True)
#     role = models.CharField(max_length=20, choices=ROLE_CHOICES)

#     staff_id = models.CharField(max_length=20, blank=True, null=True, unique=True)
#     registration_number = models.CharField(max_length=20, blank=True, null=True, unique=True)
#     department = models.CharField(max_length=100, choices=DEPARTMENT_CHOICES)

#     class_group = models.CharField(
#         # ClassGroup,
#         # on_delete=models.SET_NULL,
#         max_length=20,
#         choices=CLASSGROUP_CHOICES,
#         blank=True,
#         null=True,
#         help_text="Required if role is student"
#     )

#     USERNAME_FIELD = "email"  # Login with email
#     REQUIRED_FIELDS = []

#     objects = UserManager()  # ✅ use our custom manager

#     def save(self, *args, **kwargs):
#         if not self.staff_id and self.role in ["admin", "teacher"]:
#             self.staff_id = f"SID-{uuid.uuid4().hex[:6].upper()}"
#         if not self.registration_number and self.role == "student":
#             self.registration_number = f"REG-{uuid.uuid4().hex[:6].upper()}"
#         # Ensure students must have a class_group
#         if self.role == "student" and not self.class_group:
#             raise ValueError("Students must belong to a class group.")    
#         super().save(*args, **kwargs)

#     def __str__(self):
#         return f"{self.email} ({self.role})"


# # profile

# from django.db import models
# from django.conf import settings
# from django.utils.translation import gettext_lazy as _

# class Profile(models.Model):
#     GENDER_CHOICES = (
#         ('male', 'Male'),
#         ('female', 'Female'),
#         ('other', 'Other'),
#     )

#     user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

#     age = models.PositiveIntegerField(null=True, blank=True)
#     gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True, null=True)
#     dob = models.DateField(null=True, blank=True)
#     phone_number = models.CharField(max_length=20, blank=True, null=True)

#     # Student-only fields
#     parent_name = models.CharField(max_length=100, blank=True, null=True)
#     parent_phone = models.CharField(max_length=20, blank=True, null=True)

#     def __str__(self):
#         return f"{self.user.username} Profile"  
        
        
        
        
#         #users/serializers.py: 


# from rest_framework import serializers
# from django.contrib.auth import get_user_model
# from django.contrib.auth.tokens import default_token_generator
# from django.utils.http import urlsafe_base64_decode
# from django.utils.http import urlsafe_base64_encode
# from django.utils.encoding import force_bytes
# from django.core.mail import send_mail
# from .models import Profile
# from academics.models import Department, ClassGroup

# User = get_user_model()

# # ------------------------
# # User Serializer (read)
# # ------------------------
# class UserSerializer(serializers.ModelSerializer):
#     # Pull classgroup from Profile
#     classgroup = serializers.CharField(source="profile.classgroup.name", read_only=True)
#     profile = serializers.PrimaryKeyRelatedField(read_only=True)

#     class Meta:
#         model = User
#         fields = [
#             "id", "email", "first_name", "last_name", "role",
#             "staff_id", "registration_number", "department",
#             "classgroup", "profile"
#         ]

# # ------------------------
# # Create User Serializer (write)
# # ------------------------
# """
# class CreateUserSerializer(serializers.ModelSerializer):
#     classgroup = serializers.PrimaryKeyRelatedField(
#         queryset=ClassGroup.objects.all(),
#         required=False,
#         allow_null=True
#     )

#     class Meta:
#         model = User
#         fields = ["email", "first_name", "last_name", "role", "department", "classgroup"]

#     def create(self, validated_data):
#         classgroup = validated_data.pop("classgroup", None)
#         role = validated_data.get("role")

#         # Auto-generate staff_id or registration_number
#         if role == "student":
#             validated_data["registration_number"] = f"STU{User.objects.count()+1:04d}"
#         else:
#             validated_data["staff_id"] = f"STF{User.objects.count()+1:04d}"

#         user = User.objects.create(**validated_data)
#         user.set_unusable_password()
#         user.save()

#         # Create Profile + assign classgroup
#         Profile.objects.create(user=user, classgroup=classgroup)

#         # Generate password set link
#         uid = urlsafe_base64_encode(force_bytes(user.pk))
#         token = default_token_generator.make_token(user)
#         link = f"http://localhost:3000/set-password/{uid}/{token}/"

#         send_mail(
#             subject="Set up your password",
#             message=f"Hello {user.first_name},\n\nClick the link below to set your password:\n{link}",
#             from_email="noreply@studentmis.com",
#             recipient_list=[user.email],
#             fail_silently=True,
#         )
#         return user
# """

# # users/serializers.py
# from rest_framework import serializers
# from django.contrib.auth import get_user_model
# from django.contrib.auth.tokens import default_token_generator
# from django.utils.http import urlsafe_base64_encode
# from django.utils.encoding import force_bytes
# from django.core.mail import send_mail

# User = get_user_model()

# class CreateUserSerializer(serializers.ModelSerializer):
#     # frontend sends a ClassGroup ID here
#     class_group = serializers.IntegerField(required=False, allow_null=True)

#     class Meta:
#         model = User
#         fields = ["email", "first_name", "last_name", "role", "department", "classgroup"]

#     def validate(self, attrs):
#         role = attrs.get("role")
#         classgroup_id = attrs.get("class_group")
#         if role == "student" and not classgroup_id:
#             raise serializers.ValidationError({"classgroup": "This field is required for students."})
#         return attrs

#     def create(self, validated_data):
#         # Pull out the classgroup id the frontend sent
#         class_group_id = validated_data.pop("classgroup", None)

#         # Decide the class_group string to store on User
#         class_group_value = None
#         if validated_data.get("role") == "student":
#             # Lazy import to avoid circulars
#             from academics.models import ClassGroup
#             cg = ClassGroup.objects.get(pk=class_group_id)  # will 404 if invalid; that’s fine
#             # Your User model stores a CharField with choices like "year1", "year2", ...
#             class_group_value = f"year{cg.year}"

#         # Auto-generate IDs
#         if validated_data.get("role") == "student":
#             validated_data["registration_number"] = f"STU{User.objects.count()+1:04d}"
#         else:
#             validated_data["staff_id"] = f"STF{User.objects.count()+1:04d}"

#         user = User.objects.create(
#             **validated_data,
#             class_group=class_group_value,
#             is_active=True,
#         )
#         user.set_unusable_password()
#         user.save()

#         # Send password setup email
#         uid = urlsafe_base64_encode(force_bytes(user.pk))
#         token = default_token_generator.make_token(user)
#         link = f"http://localhost:3000/set-password/{uid}/{token}/"

#         send_mail(
#             subject="Set up your password",
#             message=f"Hello {user.first_name},\n\nClick the link below to set your password:\n{link}",
#             from_email="noreply@studentmis.com",
#             recipient_list=[user.email],
#             fail_silently=True,
#         )
#         return user



# # from rest_framework import serializers
# # from .models import User
# # from django.contrib.auth.tokens import default_token_generator
# # from django.core.mail import send_mail
# # from django.urls import reverse

# # class UserCreateSerializer(serializers.ModelSerializer):
# #     class Meta:
# #         model = User
# #         fields = ["first_name", "last_name", "email", "department", "role", "classgroup"]

# #     def create(self, validated_data):
# #         role = validated_data["role"]

# #         # Auto-generate staff_id or registration_number
# #         if role == "student":
# #             validated_data["registration_number"] = f"STU{User.objects.count()+1:04d}"
# #         else:
# #             validated_data["staff_id"] = f"STF{User.objects.count()+1:04d}"

# #         user = User.objects.create(**validated_data)
# #         user.set_unusable_password()  # no password yet
# #         user.save()

# #         # Send password setup email
# #         token = default_token_generator.make_token(user)
# #         uid = user.pk
# #         reset_link = f"http://127.0.0.1:3000/set-password/{uid}/{token}/"

# #         send_mail(
# #             "Set Your Account Password",
# #             f"Hello {user.first_name},\n\nPlease set your password using this link:\n{reset_link}",
# #             "noreply@schoolmis.com",
# #             [user.email],
# #             fail_silently=False,
# #         )

# #         return user

# # ------------------------
# # Set Password Serializer
# # ------------------------
# # class SetPasswordSerializer(serializers.Serializer):
# #     uid = serializers.CharField()
# #     token = serializers.CharField()
# #     password = serializers.CharField(write_only=True)

# #     def validate(self, data):
# #         try:
# #             user = User.objects.get(pk=data["uid"])
# #         except User.DoesNotExist:
# #             raise serializers.ValidationError("Invalid user.")

# #         if not default_token_generator.check_token(user, data["token"]):
# #             raise serializers.ValidationError("Invalid or expired token.")

# #         return data

# #     def save(self, **kwargs):
# #         user = User.objects.get(pk=self.validated_data["uid"])
# #         user.set_password(self.validated_data["password"])
# #         user.save()
# #         return user

# class SetPasswordSerializer(serializers.Serializer):
#     uidb64 = serializers.CharField()
#     token = serializers.CharField()
#     password = serializers.CharField(write_only=True)

#     def validate(self, data):
#         try:
#             uid = urlsafe_base64_decode(data["uidb64"]).decode()
#             user = User.objects.get(pk=uid)
#         except (User.DoesNotExist, ValueError, TypeError, OverflowError):
#             raise serializers.ValidationError("Invalid user.")

#         if not default_token_generator.check_token(user, data["token"]):
#             raise serializers.ValidationError("Invalid or expired token.")

#         data["user"] = user
#         return data

#     def save(self, **kwargs):
#         user = self.validated_data["user"]
#         user.set_password(self.validated_data["password"])
#         user.save()
#         return user
# # ------------------------
# # Profile Serializer
# # ------------------------
# class ProfileSerializer(serializers.ModelSerializer):
#     classgroup = serializers.CharField(source="classgroup.name", read_only=True)

#     class Meta:
#         model = Profile
#         fields = ["age", "gender", "dob", "phone_number", "parent_name", "parent_phone", "classgroup"]

    
    
    
# #academics/models.py:


# from django.db import models
# from django.conf import settings

# class Department(models.Model):
#     name = models.CharField(max_length=100, unique=True)

#     def __str__(self):
#         return self.name


# class ClassGroup(models.Model):
#     year = models.PositiveIntegerField()  # e.g. 1, 2, 3, 4
#     department = models.ForeignKey(Department, on_delete=models.CASCADE)

#     def __str__(self):
#         return f"Year {self.year} - {self.department.name}"
    

# # Assignments

# User = settings.AUTH_USER_MODEL

# class Assignment(models.Model):
#     teacher = models.ForeignKey(
#         User, 
#         on_delete=models.CASCADE, 
#         limit_choices_to={'role': 'teacher'},
#         related_name="assignments_created"
#     )
#     class_group = models.ForeignKey(
#         ClassGroup, 
#         on_delete=models.CASCADE, 
#         related_name="assignments"
#     )
#     title = models.CharField(max_length=200)
#     description = models.TextField(blank=True)
#     file = models.FileField(upload_to="assignments/")
#     deadline = models.DateTimeField()
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"{self.title} ({self.class_group})"
    
    
    
# #academics/serializers.pyy:


# from rest_framework import serializers
# from .models import ClassGroup
# from .models import Assignment

# class ClassGroupSerializer(serializers.ModelSerializer):
#     department = serializers.StringRelatedField()  # ✅ show department name instead of ID

#     class Meta:
#         model = ClassGroup
#         fields = ["id", "year", "department"]


# # Assignments


# class AssignmentSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Assignment
#         fields = "__all__"
#         read_only_fields = ["teacher", "created_at"]  
        
        
        
#         ##users/views.py:  


# from rest_framework import generics, permissions
# from django.contrib.auth import get_user_model
# from .serializers import UserSerializer, CreateUserSerializer
# from rest_framework.response import Response
# from rest_framework.views import APIView
# from django.contrib.auth.tokens import default_token_generator
# from django.utils.http import urlsafe_base64_decode

# from django.contrib.auth import get_user_model, authenticate, login
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status, permissions
# from django.contrib.auth.tokens import default_token_generator
# from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
# from django.utils.encoding import force_bytes, force_str
# from django.core.mail import send_mail
# from django.conf import settings
# from rest_framework_simplejwt.tokens import RefreshToken
# from rest_framework.exceptions import PermissionDenied

# # from .serializers import UserCreateSerializer
# from .models import User

# User = get_user_model()

# # class UserCreateView(generics.CreateAPIView):
# #     queryset = User.objects.all()
# #     serializer_class = UserSerializer
# #     permission_classes = [permissions.IsAdminUser]  # only admin can create users

# class SetPasswordView(APIView):
#     def post(self, request, uidb64, token):
#         try:
#             uid = urlsafe_base64_decode(uidb64).decode()
#             user = User.objects.get(pk=uid)
#         except (TypeError, ValueError, OverflowError, User.DoesNotExist):
#             return Response({"error": "Invalid link"}, status=400)

#         if not default_token_generator.check_token(user, token):
#             return Response({"error": "Invalid or expired token"}, status=400)

#         password = request.data.get("password")
#         if not password:
#             return Response({"error": "Password required"}, status=400)

#         user.set_password(password)
#         user.save()
#         return Response({"success": "Password set successfully"})
    
# # 🔹 Login view
# class LoginView(APIView):
#     def post(self, request):
#         identifier = request.data.get("identifier")  # staff_id OR reg_no
#         password = request.data.get("password")

#         user = authenticate(request, username=identifier, password=password)
#         if not user:
#             return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

#         refresh = RefreshToken.for_user(user)
#         return Response({
#             "access": str(refresh.access_token),
#             "refresh": str(refresh),
#             "role": user.role,
#             "staff_id": user.staff_id,
#             "registration_number": user.registration_number,
#             "email": user.email,
#         })



# # 🔹 Admin creates user
# class CreateUserView(APIView):
#     # permission_classes = [permissions.IsAdminUser]
#     queryset = User.objects.all() 
#     serializer_class = CreateUserSerializer
#     permission_classes = [permissions.IsAuthenticated]  # logged-in admins only


#     # def perform_create(self, serializer):
#     #     # Only allow admins (your business rule)
#     #     req_user = self.request.user
#     #     if getattr(req_user, "role", None) != "admin" and not req_user.is_staff:
#     #         raise PermissionDenied("Only admins can create users.")
#     #     serializer.save()


#     def post(self, request):
#         # Get fields from request
#         first_name = request.data.get("first_name")
#         last_name = request.data.get("last_name")
#         email = request.data.get("email")
#         role = request.data.get("role", "student")
#         department = request.data.get("department")
#         class_group_id = request.data.get("class_group")


#         # classgroup = request.data.get("classgroup")

#         if role == "student":
#             if not class_group_id:
#                 return Response({"error": "Students must belong to a class group."}, status=status.HTTP_400_BAD_REQUEST)

#             from academics.models import ClassGroup  # import here to avoid circular import
#             try:
#                  class_group_obj = ClassGroup.objects.get(id=class_group_id)
#                  class_group = f"year{class_group_obj.year}"
#                 # class_group = ClassGroup.objects.get(id=class_group_id)
#                 # user.class_group = class_group
#             except ClassGroup.DoesNotExist:
#                 return Response({"error": "Invalid class group ID."}, status=status.HTTP_400_BAD_REQUEST)



#         # Validate required fields
#         if not all([first_name, last_name, email, role, department]):
#             return Response({"error": "All fields are required"}, status=status.HTTP_400_BAD_REQUEST)

#         # Check duplicate email
#         if User.objects.filter(email=email).exists():
#             return Response({"error": "Email already exists"}, status=status.HTTP_400_BAD_REQUEST)

#         # Create user (auto staff_id/registration_number handled in model)
#         # user = User.objects.create(
#         #     first_name=first_name,
#         #     last_name=last_name,
#         #     email=email,
#         #     role=role,
#         #     department=department,
#         #     class_group=class_group,
#         #     is_active=True
#         # )

#         if role == "student":
#             user = User.objects.create(
#                 first_name=first_name,
#                 last_name=last_name,
#                 email=email,
#                 role=role,
#                 department=department,
#                 class_group=class_group,  # only students need this
#                 is_active=True
#             )
#         else:
#             user = User.objects.create(
#                 first_name=first_name,
#                 last_name=last_name,
#                 email=email,
#                 role=role,
#                 department=department,
#                 is_active=True
#             )

#         user.set_unusable_password()
#         user.save()
        

#         # Generate password reset link
#         uid = urlsafe_base64_encode(force_bytes(user.pk))
#         token = default_token_generator.make_token(user)
#         reset_link = f"http://localhost:3000/set-password/{uid}/{token}/"

#         # Send email
#         subject = "Set Your Password - Student MIS"
#         message = (
#             f"Hello {first_name},\n\n"
#             f"Staff ID: {user.staff_id if user.staff_id else 'N/A'}"
#             f"Registration Number: {user.registration_number if user.registration_number else 'N/A'}"
#             f"Your account has been created. Please set your password using the link below:\n"
#             f"{reset_link}\n\n"
#             f"Thank you!"
#         )
#         send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [email], fail_silently=False)

#         return Response({"message": "User created and email sent"}, status=status.HTTP_201_CREATED)


# # 🔹 Set password view
# class PasswordResetConfirmView(APIView):
#     def post(self, request, uidb64, token):
#         try:
#             uid = force_str(urlsafe_base64_decode(uidb64))
#             user = User.objects.get(pk=uid)
#         except (TypeError, ValueError, OverflowError, User.DoesNotExist):
#             return Response({"error": "Invalid link"}, status=status.HTTP_400_BAD_REQUEST)

#         if not default_token_generator.check_token(user, token):
#             return Response({"error": "Invalid or expired token"}, status=status.HTTP_400_BAD_REQUEST)

#         password = request.data.get("password")
#         confirm_password = request.data.get("confirm_password")

#         if password != confirm_password:
#             return Response({"error": "Passwords do not match"}, status=status.HTTP_400_BAD_REQUEST)

#         user.set_password(password)
#         user.save()

#         return Response({"message": "Password set successfully"}, status=status.HTTP_200_OK)


# # class CreateUserView(generics.CreateAPIView):
# #     queryset = User.objects.all()
# #     serializer_class = CreateUserSerializer
# #     permission_classes = [permissions.IsAuthenticated]  # Only logged in admins


# from rest_framework import generics
# from .serializers import SetPasswordSerializer

# class SetPasswordView(generics.GenericAPIView):
#     serializer_class = SetPasswordSerializer

#     def post(self, request, *args, **kwargs):
#         serializer = self.get_serializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response({"detail": "Password has been set successfully."})



# # profile

# from rest_framework import generics, permissions
# from .models import Profile
# from .serializers import ProfileSerializer

# class ProfileView(generics.RetrieveUpdateAPIView):
#     serializer_class = ProfileSerializer
#     permission_classes = [permissions.IsAuthenticated]

#     def get_object(self):
#         return self.request.user.profile

# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework.permissions import IsAuthenticated
# from .serializers import UserSerializer, ProfileSerializer

# class MeView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         serializer = UserSerializer(request.user)
#         return Response(serializer.data)





#      #academics/views.py:
    
    
# from rest_framework import viewsets
# from .models import ClassGroup
# from .serializers import ClassGroupSerializer
# from rest_framework import generics, permissions
# from .models import Assignment
# from .serializers import AssignmentSerializer

# class ClassGroupViewSet(viewsets.ReadOnlyModelViewSet):
#     queryset = ClassGroup.objects.all()
#     serializer_class = ClassGroupSerializer



# # Assignments

# class AssignmentListCreateView(generics.ListCreateAPIView):
#     queryset = Assignment.objects.all()
#     serializer_class = AssignmentSerializer
#     permission_classes = [permissions.IsAuthenticated]

#     # def get_queryset(self):
#     #     user = self.request.user
#     #     if user.role == 'teacher':
#     #         return Assignment.objects.filter(teacher=user)
#     #     elif user.role == 'student':
#     #         return Assignment.objects.filter(class_group=user.class_group)
#     #     return Assignment.objects.none()

#     def get_queryset(self):
#         user = self.request.user
#         if user.role == 'teacher':
#             return Assignment.objects.filter(teacher=user)
#         elif user.role == 'student' and user.class_group:
#             return Assignment.objects.filter(class_group=user.class_group)
#         return Assignment.objects.none()


#     def perform_create(self, serializer):
#         serializer.save(teacher=self.request.user)
        
        


        
# # CreateUser.js:  


# import React, { useState, useEffect } from "react";
# import axios from "axios";

# function CreateUser() {
#     const [formData, setFormData] = useState({
#         email: "",
#         first_name: "",
#         last_name: "",
#         role: "student",
#         department: "",
#         classgroup: ""
#     });

#     const [departments] = useState([
#         "Administration",
#         "Teaching Staff",
#         "Javascript",
#         "Python",
#         "Kotlin",
#         "HTML"
#     ]);

#     const [classGroups, setClassGroups] = useState([]);

#     // Fetch ClassGroups from backend
#     useEffect(() => {
#         axios.get("http://localhost:8000/api/academics/classgroups/")
#             .then((res) => setClassGroups(res.data))
#             .catch((err) => console.error("Error fetching classgroups:", err));
#     }, []);

#     // const handleChange = (e) => {
#     //     setFormData({ ...formData, [e.target.name]: e.target.value });
#     //
#     // };

#     // const handleChange = (e) => {
#     //     const { name, value } = e.target;
#     //     setFormData({
#     //         ...formData,
#     //         [name]: name === "classgroup" ? Number(value) : value
#     //     });
#     // };

#     const handleChange = (e) => {
#         const { name, value } = e.target;
#         setFormData({
#             ...formData,
#             [name]: name === "classgroup" ? parseInt(value, 10) : value
#         });
#     };





#     // const handleChange = (e) => {
#     //     const { name, value } = e.target;
#     //     setFormData({ ...formData, [name]: name === "classgroup" ? Number(value) : value });
#     // };




#     // const handleSubmit = (e) => {
#     //     e.preventDefault();
#     //     axios.post("http://localhost:8000/api/users/create/", formData, {
#     //         headers: {
#     //             Authorization: `Bearer ${localStorage.getItem("access")}`
#     //         }
#     //     })
#     //         .then((res) => {
#     //             alert("User created successfully!");
#     //         })
#     //         .catch((err) => {
#     //             console.error(err.response?.data || err.message);
#     //             alert("Error creating user.");
#     //         });
#     // };

#     const handleSubmit = (e) => {
#         e.preventDefault();

#         let dataToSend = { ...formData };

#         if (formData.role !== "student") {
#             delete dataToSend.classgroup;
#         }

#         if (formData.role === "student" && !formData.classgroup) {
#             alert("Please select a class group for the student.");
#             return;
#         }

#         if (dataToSend.classgroup) {
#             dataToSend.class_group = dataToSend.classgroup;
#             delete dataToSend.classgroup;
#         }

#         axios.post("http://localhost:8000/api/users/create/", dataToSend, {
#             headers: {
#                 "Content-Type": "application/json",
#                 Authorization: `Bearer ${localStorage.getItem("access")}`
#             }
#         })
#             .then((res) => {
#                 alert("User created successfully!");
#                 setFormData({
#                     email: "",
#                     first_name: "",
#                     last_name: "",
#                     role: "student",
#                     department: "",
#                     classgroup: ""
#                 });
#             })
#             .catch((err) => {
#                 console.error(err.response?.data || err.message);
#                 if (err.response?.status === 401) {
#                     alert("Unauthorized. Please login again.");
#                 } else {
#                     alert("Error creating user.");
#                 }
#             });
#     };



#     return (
#         <form onSubmit={handleSubmit}>
#             <input type="email" name="email" placeholder="Email" onChange={handleChange} />
#             <input type="text" name="first_name" placeholder="First Name" onChange={handleChange} />
#             <input type="text" name="last_name" placeholder="Last Name" onChange={handleChange} />

#             {/* Role dropdown */}
#             <select name="role" onChange={handleChange} value={formData.role}>
#                 <option value="student">Student</option>
#                 <option value="teacher">Teacher</option>
#                 <option value="admin">Admin</option>
#             </select>

#             {/* Department dropdown */}
#             <select name="department" onChange={handleChange}>
#                 <option value="">-- Select Department --</option>
#                 {departments.map((dept, idx) => (
#                     <option key={idx} value={dept}>{dept}</option>
#                 ))}
#             </select>

#             {/* Classgroup dropdown (only when student) */}
#             {formData.role === "student" && (
#                 <select name="classgroup" onChange={handleChange}>
#                     <option value="">-- Select Class Group --</option>
#                     {classGroups.map((cg) => (
#                         <option key={cg.id} value={cg.id}>
#                             {cg.department} - Year {cg.year}
#                         </option>
#                     ))}
#                 </select>
#             )}

#             <button type="submit">Create User</button>
#         </form>
#     );
# }

# export default CreateUser;