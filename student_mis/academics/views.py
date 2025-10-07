from rest_framework import viewsets
from .models import ClassGroup
from .serializers import ClassGroupSerializer
from rest_framework import generics, permissions
from rest_framework.permissions import AllowAny
from .models import Assignment, Submission
from .serializers import AssignmentSerializer, SubmissionSerializer

class ClassGroupViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ClassGroup.objects.all()
    serializer_class = ClassGroupSerializer
    permission_classes = [AllowAny]


# Assignments

class AssignmentListCreateView(generics.ListCreateAPIView):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    # def get_queryset(self):
    #     user = self.request.user
    #     if user.role == 'teacher':
    #         return Assignment.objects.filter(teacher=user)
    #     elif user.role == 'student':
    #         return Assignment.objects.filter(class_group=user.class_group)
    #     return Assignment.objects.none()


    #Now That im almost done, i have that problem of the classgroup dropdown being blank when creating a user. Could the problem also be CreateUser. Js . If so, paste me the latest update you have of createuser.js

    def get_queryset(self):
        user = self.request.user
        if user.role == 'teacher':
            return Assignment.objects.filter(teacher=user)
        elif user.role == 'student' and user.class_group:
            return Assignment.objects.filter(class_group=user.class_group)
        return Assignment.objects.none()


    def perform_create(self, serializer):
        serializer.save(teacher=self.request.user)


# Student Submits Assignment
# academics/views.py

from django.shortcuts import get_object_or_404

class SubmitAssignmentView(generics.CreateAPIView):
    serializer_class = SubmissionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        assignment_id = self.request.data.get("assignment")
        assignment = get_object_or_404(Assignment, id=assignment_id)
        serializer.save(student=self.request.user, assignment=assignment)


# class SubmitAssignmentView(generics.CreateAPIView):
#     serializer_class = SubmissionSerializer
#     permission_classes = [permissions.IsAuthenticated]

#     def perform_create(self, serializer):
#         serializer.save(student=self.request.user)


#Teacher Views Submissions

class AssignmentSubmissionsView(generics.ListAPIView):
    serializer_class = SubmissionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "teacher":
            # Only submissions for teacher’s assignments
            return Submission.objects.filter(assignment__teacher=user)
        elif user.role == "student":
            return Submission.objects.filter(student=user)
        return Submission.objects.none()
    
# Per Assignment Submissions
class AssignmentDetailSubmissionsView(generics.ListAPIView):
    serializer_class = SubmissionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        assignment_id = self.kwargs["pk"]
        user = self.request.user

        if user.role == "teacher":
            # Only teacher who owns this assignment can see its submissions
            return Submission.objects.filter(assignment__id=assignment_id, assignment__teacher=user)
        elif user.role == "student":
            # Student can only see their own submission for that assignment
            return Submission.objects.filter(assignment__id=assignment_id, student=user)
        return Submission.objects.none()
