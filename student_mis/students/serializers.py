# from rest_framework import serializers
# from django.contrib.auth import get_user_model
# from django.contrib.auth.tokens import default_token_generator
# from django.utils.http import urlsafe_base64_encode
# from django.utils.encoding import force_bytes
# from django.core.mail import send_mail

# User = get_user_model()

# class UserSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = ["id", "email", "first_name", "last_name", "role", "staff_id", "registration_number", "department", "classgroup"]

# class CreateUserSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = ["email", "first_name", "last_name", "role", "department" , "classgroup"]

#     def create(self, validated_data):
#         user = User.objects.create(**validated_data)
#         user.set_unusable_password()
#         user.save()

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
    

# from rest_framework import serializers
# from .models import User
# from django.contrib.auth.tokens import default_token_generator
# from django.core.mail import send_mail
# from django.urls import reverse

# class UserCreateSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = ["first_name", "last_name", "email", "department", "role", "classgroup"]

#     def create(self, validated_data):
#         role = validated_data["role"]

#         # Auto-generate staff_id or registration_number
#         if role == "student":
#             validated_data["registration_number"] = f"STU{User.objects.count()+1:04d}"
#         else:
#             validated_data["staff_id"] = f"STF{User.objects.count()+1:04d}"

#         user = User.objects.create(**validated_data)
#         user.set_unusable_password()  # no password yet
#         user.save()

#         # Send password setup email
#         token = default_token_generator.make_token(user)
#         uid = user.pk
#         reset_link = f"http://127.0.0.1:3000/set-password/{uid}/{token}/"

#         send_mail(
#             "Set Your Account Password",
#             f"Hello {user.first_name},\n\nPlease set your password using this link:\n{reset_link}",
#             "noreply@schoolmis.com",
#             [user.email],
#             fail_silently=False,
#         )

#         return user


# from django.contrib.auth.tokens import default_token_generator
# from rest_framework import serializers
# from .models import User

# class SetPasswordSerializer(serializers.Serializer):
#     uid = serializers.IntegerField()
#     token = serializers.CharField()
#     password = serializers.CharField(write_only=True)

#     def validate(self, data):
#         try:
#             user = User.objects.get(pk=data["uid"])
#         except User.DoesNotExist:
#             raise serializers.ValidationError("Invalid user.")

#         if not default_token_generator.check_token(user, data["token"]):
#             raise serializers.ValidationError("Invalid or expired token.")

#         return data

#     def save(self, **kwargs):
#         user = User.objects.get(pk=self.validated_data["uid"])
#         user.set_password(self.validated_data["password"])
#         user.save()
#         return user


# # profile

# from rest_framework import serializers
# from .models import Profile

# class ProfileSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Profile
#         fields = ["age", "gender", "dob", "phone_number", "parent_name", "parent_phone"]
