from django.urls import path
from .views import CreateUserView, SetPasswordView, LoginView
from .auth_backend import CustomTokenObtainPairView
from .views import ProfileView, MeView
from . import views
from .views import RecentActivitiesView

urlpatterns = [
    path("login/", LoginView.as_view(), name="login"),
    path("create/", CreateUserView.as_view(), name="create-user"),
    # path("set-password/<uidb64>/<token>/", SetPasswordView.as_view(), name="set-password"),
    path("token/", CustomTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("set-password/", SetPasswordView.as_view(), name="set-password"),
    path("profile/", ProfileView.as_view(), name="user-profile"),
    path("me/", MeView.as_view(), name="me"),
    path('admin-stats/', views.admin_dashboard_stats, name='admin-stats'),
    path('recent-activity/', views.recent_activity, name='recent-activity'),
    path("recent-activities/", RecentActivitiesView.as_view(), name="recent-activities"),

]
