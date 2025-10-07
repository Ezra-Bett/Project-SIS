from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    # Fields shown in the list view
    list_display = ("email", "first_name", "last_name", "role", "staff_id", "registration_number", "is_staff", "is_superuser")
    list_filter = ("role", "is_staff", "is_superuser")

    # Fields when viewing/editing a user
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Personal info", {"fields": ("first_name", "last_name", "department", "class_group")}),
        ("Role & IDs", {"fields": ("role", "staff_id", "registration_number")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )

    # Fields when creating a new user
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "first_name", "last_name", "role", "department", "class_group", "password1", "password2"),
        }),
    )

    search_fields = ("email", "staff_id", "registration_number")
    ordering = ("email",)



# profile

from django.contrib import admin
from .models import User, Profile

class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False

class UserAdmin(admin.ModelAdmin):
    list_display = ("username", "email", "first_name", "last_name", "role", "department", "classgroup")
    inlines = [ProfileInline]

# admin.site.register(User, UserAdmin)
admin.site.register(Profile)