from django.contrib import admin
from accounts.models import CustomUser, Profile
from django.contrib.auth.admin import UserAdmin
from django.utils.html import format_html
# Register your models here.


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):

    model = CustomUser

    
    list_display = ("email", "username", "is_staff", "is_active")
    list_filter = ("is_staff", "is_active", "is_superuser", "groups")

   
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Personal Info", {"fields": ("username", "first_name", "last_name")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("Important Dates", {"fields": ("last_login", "date_joined")}),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "username", "password1", "password2", "is_staff", "is_active"),
        }),
    )

    search_fields = ("email", "username")
    ordering = ("email",)

    def has_add_permission(self, request):
        return False  
    def has_change_permission(self, request, obj=None):
        return False  
    def has_delete_permission(self, request, obj=None):
        return False 

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ["user",'avatar_preview', "created_at"]
    readonly_fields = ["created_at"]

    def avatar_preview(self, obj):
        if obj.avatar:
            return format_html(
                '<img src="{}" width="60" height="60" style="border-radius:50%;" />',
                obj.avatar.url
            )
        return "No Image"
    
    avatar_preview.short_description = "Avatar"

    def has_add_permission(self, request):
        return False 

    def has_change_permission(self, request, obj=None):
        return False  

    def has_delete_permission(self, request, obj=None):
        return False  