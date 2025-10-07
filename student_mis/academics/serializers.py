from rest_framework import serializers
from .models import ClassGroup
from .models import Assignment, Submission

class ClassGroupSerializer(serializers.ModelSerializer):
    department = serializers.StringRelatedField()  # ✅ show department name instead of ID

    class Meta:
        model = ClassGroup
        fields = ["id", "year", "department"]


# Assignments


# class AssignmentSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Assignment
#         fields = "__all__"
#         read_only_fields = ["teacher", "created_at"]


class AssignmentSerializer(serializers.ModelSerializer):
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = Assignment
        fields = "__all__"
        read_only_fields = ["teacher", "created_at"]

    def get_file_url(self, obj):
        request = self.context.get("request")
        if obj.file and request:
            return request.build_absolute_uri(obj.file.url)
        return None


# class SubmissionSerializer(serializers.ModelSerializer):
#     student = serializers.StringRelatedField(read_only=True)  # show student email
#     assignment = serializers.PrimaryKeyRelatedField(queryset=Assignment.objects.all())

#     class Meta:
#         model = Submission
#         fields = "__all__"
#         read_only_fields = ["student", "submitted_at", "is_late"]

# class SubmissionSerializer(serializers.ModelSerializer):
#     student_name = serializers.CharField(source="student.get_full_name", read_only=True)
#     student_email = serializers.EmailField(source="student.email", read_only=True)
#     file_url = serializers.SerializerMethodField()

#     class Meta:
#         model = Submission
#         fields = ["id", "assignment", "student", "student_name", "student_email", "file", "file_url", "submitted_at"]

#     def get_file_url(self, obj):
#         request = self.context.get("request")
#         if obj.file and request:
#             return request.build_absolute_uri(obj.file.url)
#         return None

# academics/serializers.py
class SubmissionSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source="student.get_full_name", read_only=True)
    student_email = serializers.EmailField(source="student.email", read_only=True)
    file_url = serializers.SerializerMethodField()
    assignment = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Submission
        fields = [
            "id",
            "assignment",
            "student",
            "student_name",
            "student_email",
            "file",
            "file_url",
            "submitted_at",
            "is_late",
        ]
        read_only_fields = ["student", "submitted_at", "is_late"]

    def get_file_url(self, obj):
        request = self.context.get("request")
        if obj.file and request:
            return request.build_absolute_uri(obj.file.url)
        return None

