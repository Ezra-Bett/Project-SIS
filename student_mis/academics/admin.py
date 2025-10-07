from django.contrib import admin
from .models import Department, ClassGroup

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("id", "name")

@admin.register(ClassGroup)
class ClassGroupAdmin(admin.ModelAdmin):
    list_display = ("id", "year", "department")
    list_filter = ("department", "year")


# from academics.models import Department, ClassGroup

# # Create Departments
# departments = ["Javascript", "Python", "Kotlin", "HTML"]
# for dept_name in departments:
#     Department.objects.get_or_create(name=dept_name)

# # Create ClassGroups (Year 1–4 for each department except Administration)
# for dept in Department.objects.exclude(name="Administration"):
#     for year in range(1, 5):
#         ClassGroup.objects.get_or_create(year=year, department=dept)

# print("✅ Departments and ClassGroups seeded successfully!")
