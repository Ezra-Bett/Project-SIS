from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_decode
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.core.mail import send_mail
from .models import Profile
from academics.models import Department, ClassGroup

User = get_user_model()

# ------------------------
# User Serializer (read)
# ------------------------
class UserSerializer(serializers.ModelSerializer):
    # Pull classgroup from Profile(Updated Not To)
    # classgroup = serializers.CharField(source="profile.classgroup.name", read_only=True)

    classgroup = serializers.StringRelatedField(source="class_group", read_only=True)

    profile = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = User
        fields = [
            "id", "email", "first_name", "last_name", "role",
            "staff_id", "registration_number", "department",
            "classgroup", "profile"
        ]

# ------------------------
# Create User Serializer (write)
# ------------------------
"""
class CreateUserSerializer(serializers.ModelSerializer):
    classgroup = serializers.PrimaryKeyRelatedField(
        queryset=ClassGroup.objects.all(),
        required=False,
        allow_null=True
    )

    class Meta:
        model = User
        fields = ["email", "first_name", "last_name", "role", "department", "classgroup"]

    def create(self, validated_data):
        classgroup = validated_data.pop("classgroup", None)
        role = validated_data.get("role")

        # Auto-generate staff_id or registration_number
        if role == "student":
            validated_data["registration_number"] = f"STU{User.objects.count()+1:04d}"
        else:
            validated_data["staff_id"] = f"STF{User.objects.count()+1:04d}"

        user = User.objects.create(**validated_data)
        user.set_unusable_password()
        user.save()

        # Create Profile + assign classgroup
        Profile.objects.create(user=user, classgroup=classgroup)

        # Generate password set link
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = default_token_generator.make_token(user)
        link = f"http://localhost:3000/set-password/{uid}/{token}/"

        send_mail(
            subject="Set up your password",
            message=f"Hello {user.first_name},\n\nClick the link below to set your password:\n{link}",
            from_email="noreply@studentmis.com",
            recipient_list=[user.email],
            fail_silently=True,
        )
        return user
"""

# users/serializers.py
from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.core.mail import send_mail

User = get_user_model()

class CreateUserSerializer(serializers.ModelSerializer):
    # frontend sends a ClassGroup ID here
    # class_group = serializers.IntegerField(required=False, allow_null=True)

    class_group = serializers.PrimaryKeyRelatedField(
        queryset=ClassGroup.objects.all(),
        required=False,
        allow_null=True
    )

    class Meta:
        model = User
        fields = ["email", "first_name", "last_name", "role", "department", "classgroup"]

    def validate(self, attrs):
        role = attrs.get("role")
        class_group_id = attrs.get("class_group")
        if role == "student" and not class_group_id:
            raise serializers.ValidationError({"classgroup": "This field is required for students."})
        return attrs

    def create(self, validated_data):
        # Pull out the classgroup id the frontend sent
        class_group_id = validated_data.pop("classgroup", None)

        # Decide the class_group string to store on User
        class_group_value = None
        if validated_data.get("role") == "student":
            # Lazy import to avoid circulars
            from academics.models import ClassGroup
            cg = ClassGroup.objects.get(pk=class_group_id)  # will 404 if invalid; that’s fine
            # Your User model stores a CharField with choices like "year1", "year2", ...
            class_group_value = f"year{cg.year}"

        # Auto-generate IDs
        if validated_data.get("role") == "student":
            validated_data["registration_number"] = f"STU{User.objects.count()+1:04d}"
        else:
            validated_data["staff_id"] = f"STF{User.objects.count()+1:04d}"

        user = User.objects.create(
            **validated_data,
            class_group=class_group_value,
            is_active=True,
        )
        user.set_unusable_password()
        user.save()

        # Send password setup email
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = default_token_generator.make_token(user)
        link = f"http://localhost:3000/set-password/{uid}/{token}/"

        send_mail(
            subject="Set up your password",
            message=f"Hello {user.first_name},\n\nClick the link below to set your password:\n{link}",
            from_email="noreply@studentmis.com",
            recipient_list=[user.email],
            fail_silently=True,
        )
        return user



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

# ------------------------
# Set Password Serializer
# ------------------------
# class SetPasswordSerializer(serializers.Serializer):
#     uid = serializers.CharField()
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

class SetPasswordSerializer(serializers.Serializer):
    uidb64 = serializers.CharField()
    token = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        try:
            uid = urlsafe_base64_decode(data["uidb64"]).decode()
            user = User.objects.get(pk=uid)
        except (User.DoesNotExist, ValueError, TypeError, OverflowError):
            raise serializers.ValidationError("Invalid user.")

        if not default_token_generator.check_token(user, data["token"]):
            raise serializers.ValidationError("Invalid or expired token.")

        data["user"] = user
        return data

    def save(self, **kwargs):
        user = self.validated_data["user"]
        user.set_password(self.validated_data["password"])
        user.save()
        return user
# ------------------------
# Profile Serializer
# ------------------------
class ProfileSerializer(serializers.ModelSerializer):
    classgroup = serializers.CharField(source="classgroup.name", read_only=True)

    class Meta:
        model = Profile
        fields = ["age", "gender", "dob", "phone_number", "parent_name", "parent_phone", "classgroup"]


