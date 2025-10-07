from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import ClassGroupViewSet, AssignmentListCreateView, SubmitAssignmentView, AssignmentSubmissionsView, AssignmentDetailSubmissionsView

router = DefaultRouter()
router.register("classgroups", ClassGroupViewSet, basename="classgroups")

urlpatterns = [
    path("", include(router.urls)),  # include router URLs
    path("assignments/", AssignmentListCreateView.as_view(), name="assignment-list-create"),
    path("submit/", SubmitAssignmentView.as_view(), name="submit-assignment"),
    path("submissions/", AssignmentSubmissionsView.as_view(), name="view-submissions"),
    path("assignments/<int:pk>/submissions/", AssignmentDetailSubmissionsView.as_view(), name="assignment-detail-submissions"),
]

