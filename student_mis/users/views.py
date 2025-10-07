from rest_framework import generics, permissions
from django.contrib.auth import get_user_model
from .serializers import UserSerializer, CreateUserSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_decode

from django.contrib.auth import get_user_model, authenticate, login
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.core.mail import send_mail
from django.conf import settings
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.exceptions import PermissionDenied

# from .serializers import UserCreateSerializer
from .models import User

User = get_user_model()

# class UserCreateView(generics.CreateAPIView):
#     queryset = User.objects.all()
#     serializer_class = UserSerializer
#     permission_classes = [permissions.IsAdminUser]  # only admin can create users

class SetPasswordView(APIView):
    def post(self, request, uidb64, token):
        try:
            uid = urlsafe_base64_decode(uidb64).decode()
            user = User.objects.get(pk=uid)
        except (TypeError, ValueError, OverflowError, User.DoesNotExist):
            return Response({"error": "Invalid link"}, status=400)

        if not default_token_generator.check_token(user, token):
            return Response({"error": "Invalid or expired token"}, status=400)

        password = request.data.get("password")
        if not password:
            return Response({"error": "Password required"}, status=400)

        user.set_password(password)
        user.save()
        return Response({"success": "Password set successfully"})
    
# 🔹 Login view
class LoginView(APIView):
    def post(self, request):
        identifier = request.data.get("identifier")  # staff_id OR reg_no
        password = request.data.get("password")

        user = authenticate(request, username=identifier, password=password)
        if not user:
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

        refresh = RefreshToken.for_user(user)
        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "role": user.role,
            "staff_id": user.staff_id,
            "registration_number": user.registration_number,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
        })



# 🔹 Admin creates user
class CreateUserView(APIView):
    # permission_classes = [permissions.IsAdminUser]
    queryset = User.objects.all() 
    serializer_class = CreateUserSerializer
    permission_classes = [permissions.IsAuthenticated]  # logged-in admins only


    # def perform_create(self, serializer):
    #     # Only allow admins (your business rule)
    #     req_user = self.request.user
    #     if getattr(req_user, "role", None) != "admin" and not req_user.is_staff:
    #         raise PermissionDenied("Only admins can create users.")
    #     serializer.save()


    def post(self, request):
        # Get fields from request
        first_name = request.data.get("first_name")
        last_name = request.data.get("last_name")
        email = request.data.get("email")
        role = request.data.get("role", "student")
        department = request.data.get("department")
        class_group_id = request.data.get("class_group")


        if role == "student" and not class_group_id:
            return Response({"error": "Students must belong to a class group."}, status=400)

        class_group_obj = None
        if class_group_id:
            from academics.models import ClassGroup
            try:
                class_group_obj = ClassGroup.objects.get(id=class_group_id)
            except ClassGroup.DoesNotExist:
                return Response({"error": "Invalid class group ID."}, status=400)
 

        # classgroup = request.data.get("classgroup")

        # if role == "student":
        #     if not class_group_id:
        #         return Response({"error": "Students must belong to a class group."}, status=status.HTTP_400_BAD_REQUEST)

        #     from academics.models import ClassGroup  # import here to avoid circular import
        #     try:
        #          class_group_obj = ClassGroup.objects.get(id=class_group_id)
        #          class_group = f"year{class_group_obj.year}"
        #         # class_group = ClassGroup.objects.get(id=class_group_id)
        #         # user.class_group = class_group
        #     except ClassGroup.DoesNotExist:
        #         return Response({"error": "Invalid class group ID."}, status=status.HTTP_400_BAD_REQUEST)



        # Validate required fields
        if not all([first_name, last_name, email, role, department]):
            return Response({"error": "All fields are required"}, status=status.HTTP_400_BAD_REQUEST)

        # Check duplicate email
        if User.objects.filter(email=email).exists():
            return Response({"error": "Email already exists"}, status=status.HTTP_400_BAD_REQUEST)

        # Create user (auto staff_id/registration_number handled in model)
        # user = User.objects.create(
        #     first_name=first_name,
        #     last_name=last_name,
        #     email=email,
        #     role=role,
        #     department=department,
        #     class_group=class_group,
        #     is_active=True
        # )

        user = User.objects.create(
        first_name=first_name,
        last_name=last_name,
        email=email,
        role=role,
        department=department,
        class_group=class_group_obj,  # now a FK
        is_active=True
    )

        # if role == "student":
        #     user = User.objects.create(
        #         first_name=first_name,
        #         last_name=last_name,
        #         email=email,
        #         role=role,
        #         department=department,
        #         class_group=class_group,  # only students need this
        #         is_active=True
        #     )
        # else:
        #     user = User.objects.create(
        #         first_name=first_name,
        #         last_name=last_name,
        #         email=email,
        #         role=role,
        #         department=department,
        #         is_active=True
        #     )


        user.set_unusable_password()
        user.save()
        

        # Generate password reset link
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = default_token_generator.make_token(user)
        reset_link = f"http://localhost:3000/set-password/{uid}/{token}/"

        # Send email
        subject = "Set Your Password - Student MIS"
        message = (
            f"Hello {first_name},\n\n"
            f"Staff ID: {user.staff_id if user.staff_id else 'N/A'}"
            f"Registration Number: {user.registration_number if user.registration_number else 'N/A'}"
            f"Your account has been created. Please set your password using the link below:\n"
            f"{reset_link}\n\n"
            f"Thank you!"
        )
        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [email], fail_silently=False)

        return Response({"message": "User created and email sent"}, status=status.HTTP_201_CREATED)


# 🔹 Set password view
class PasswordResetConfirmView(APIView):
    def post(self, request, uidb64, token):
        try:
            uid = force_str(urlsafe_base64_decode(uidb64))
            user = User.objects.get(pk=uid)
        except (TypeError, ValueError, OverflowError, User.DoesNotExist):
            return Response({"error": "Invalid link"}, status=status.HTTP_400_BAD_REQUEST)

        if not default_token_generator.check_token(user, token):
            return Response({"error": "Invalid or expired token"}, status=status.HTTP_400_BAD_REQUEST)

        password = request.data.get("password")
        confirm_password = request.data.get("confirm_password")

        if password != confirm_password:
            return Response({"error": "Passwords do not match"}, status=status.HTTP_400_BAD_REQUEST)

        user.set_password(password)
        user.save()

        return Response({"message": "Password set successfully"}, status=status.HTTP_200_OK)


# class CreateUserView(generics.CreateAPIView):
#     queryset = User.objects.all()
#     serializer_class = CreateUserSerializer
#     permission_classes = [permissions.IsAuthenticated]  # Only logged in admins


from rest_framework import generics
from .serializers import SetPasswordSerializer

class SetPasswordView(generics.GenericAPIView):
    serializer_class = SetPasswordSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"detail": "Password has been set successfully."})



# profile

from rest_framework import generics, permissions
from .models import Profile
from .serializers import ProfileSerializer

class ProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user.profile

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .serializers import UserSerializer, ProfileSerializer

class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)
    
# Admin Dashboard Stats

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from django.contrib.auth import get_user_model

User = get_user_model()

@api_view(['GET'])
@permission_classes([IsAdminUser])
def admin_dashboard_stats(request):
    total_users = User.objects.count()
    total_teachers = User.objects.filter(role='teacher').count()
    total_students = User.objects.filter(role='student').count()

    return Response({
        'total_users': total_users,
        'total_teachers': total_teachers,
        'total_students': total_students,
    })


from django.utils import timezone

@api_view(['GET'])
@permission_classes([IsAdminUser])
def recent_activity(request):
    activities = [
        {"description": "User John created a new class.", "timestamp": timezone.now()},
        {"description": "Teacher Mary uploaded an assignment.", "timestamp": timezone.now()},
        {"description": "Student Alex submitted homework.", "timestamp": timezone.now()},
    ]
    return Response(activities)


#Admin Activity

from .models import Activity

class RecentActivitiesView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        activities = Activity.objects.order_by('-timestamp')[:10]
        data = [
            {
                "user": activity.user.username if activity.user else "System",
                "action": activity.action,
                "timestamp": activity.timestamp,
            }
            for activity in activities
        ]
        return Response(data)


