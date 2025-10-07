from django.contrib.auth.backends import BaseBackend
from django.contrib.auth import get_user_model, authenticate
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework import serializers

User = get_user_model()


class CustomAuthBackend(BaseBackend):
    """
    Authenticate using staff_id (for admin/teacher) or registration_number (for student).
    """
    def authenticate(self, request, username=None, password=None, **kwargs):
        try:
            # First, try staff_id
            user = User.objects.filter(staff_id=username).first()
            if not user:
                # Try registration_number
                user = User.objects.filter(registration_number=username).first()

            if user and user.check_password(password):
                return user
        except User.DoesNotExist:
            return None
        return None

    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None
        
class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    identifier = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        identifier = attrs.get("identifier")
        password = attrs.get("password")

        # Authenticate using custom backend
        user = authenticate(username=identifier, password=password)
        if not user:
            raise serializers.ValidationError("Invalid credentials")

        # Create JWT manually
        refresh = self.get_token(user)

        return {
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "role": user.role,
            "staff_id": user.staff_id,
            "registration_number": user.registration_number,
            "email": user.email,
        }


class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer
