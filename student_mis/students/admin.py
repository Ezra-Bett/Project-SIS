# from django.contrib import admin
# from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
# from .models import User

# @admin.register(User)
# class UserAdmin(BaseUserAdmin):
#     # Fields shown in the list view
#     list_display = ("email", "first_name", "last_name", "role", "staff_id", "registration_number", "is_staff", "is_superuser")
#     list_filter = ("role", "is_staff", "is_superuser")

#     # Fields when viewing/editing a user
#     fieldsets = (
#         (None, {"fields": ("email", "password")}),
#         ("Personal info", {"fields": ("first_name", "last_name", "department")}),
#         ("Role & IDs", {"fields": ("role", "staff_id", "registration_number")}),
#         ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
#         ("Important dates", {"fields": ("last_login", "date_joined")}),
#     )

#     # Fields when creating a new user
#     add_fieldsets = (
#         (None, {
#             "classes": ("wide",),
#             "fields": ("email", "first_name", "last_name", "role", "department", "password1", "password2"),
#         }),
#     )

#     search_fields = ("email", "staff_id", "registration_number")
#     ordering = ("email",)



# # profile

# from django.contrib import admin
# from .models import User, Profile

# class ProfileInline(admin.StackedInline):
#     model = Profile
#     can_delete = False

# class UserAdmin(admin.ModelAdmin):
#     list_display = ("username", "email", "first_name", "last_name", "role", "department")
#     inlines = [ProfileInline]

# # admin.site.register(User, UserAdmin)
# admin.site.register(Profile)


# from django.contrib import admin
# from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
# from django import forms
# from .models import User, Profile


# # Custom form to validate student class_group requirement
# class UserAdminForm(forms.ModelForm):
#     class Meta:
#         model = User
#         fields = "__all__"

#     def clean(self):
#         cleaned_data = super().clean()
#         role = cleaned_data.get("role")
#         class_group = cleaned_data.get("class_group")

#         if role == "student" and not class_group:
#             raise forms.ValidationError("Students must have a class group.")

#         return cleaned_data


# # Inline Profile
# class ProfileInline(admin.StackedInline):
#     model = Profile
#     can_delete = False


# # Main UserAdmin
# @admin.register(User)
# class UserAdmin(BaseUserAdmin):
#     form = UserAdminForm

#     # Fields shown in list view
#     list_display = (
#         "email",
#         "first_name",
#         "last_name",
#         "role",
#         "department",
#         "class_group",
#         "staff_id",
#         "registration_number",
#         "is_staff",
#         "is_superuser",
#     )
#     list_filter = ("role", "department", "class_group", "is_staff", "is_superuser")
#     search_fields = ("email", "staff_id", "registration_number")
#     ordering = ("email",)

#     inlines = [ProfileInline]

#     # Fields when viewing/editing a user
#     fieldsets = (
#         (None, {"fields": ("email", "password")}),
#         ("Personal info", {"fields": ("first_name", "last_name", "department", "class_group")}),
#         ("Role & IDs", {"fields": ("role", "staff_id", "registration_number")}),
#         ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
#         ("Important dates", {"fields": ("last_login", "date_joined")}),
#     )

#     # Fields when creating a new user
#     add_fieldsets = (
#         (None, {
#             "classes": ("wide",),
#             "fields": (
#                 "email",
#                 "first_name",
#                 "last_name",
#                 "role",
#                 "department",
#                 "class_group",   # now visible in add form
#                 "password1",
#                 "password2",
#             ),
#         }),
#     )


# # Register Profile separately too (if you want to access it independently)
# @admin.register(Profile)
# class ProfileAdmin(admin.ModelAdmin):
#     list_display = ("user",)
